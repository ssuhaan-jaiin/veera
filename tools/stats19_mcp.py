import os
import sys
import pandas as pd
from typing import Any, Dict, List, Optional
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

# Metropolitan Police (London) boroughs - police_force code 1
# These are the local_authority_district codes for London boroughs
LONDON_AUTHORITY_CODES = [
    61, 62, 63, 64, 65, 66, 67, 68, 69, 70,
    71, 72, 73, 74, 75, 76, 77, 78, 79, 80,
    81, 82, 83, 84, 85, 86, 87, 88, 89, 90,
    91, 92, 93, 94, 95, 96, 97, 98, 99, 100
]

# Police force codes
POLICE_FORCE_CODES = {
    1: 'Metropolitan Police',  # London
    3: 'Merseyside',          # Liverpool
    4: 'Greater Manchester',
    5: 'West Midlands',       # Birmingham
    6: 'West Yorkshire',      # Leeds
}

# Load environment variables
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("stats19_server")

# File paths with fallbacks
COLLISIONS_FILE = os.getenv("STATS19_COLLISIONS_PATH", "data/uk/collisions_2020_2024.csv")
CASUALTIES_FILE = os.getenv("STATS19_CASUALTIES_PATH", "data/uk/casualties_2020_2024.csv")

import threading
import time

# Global DataFrames
collisions_df = pd.DataFrame()
casualties_df = pd.DataFrame()
_data_loaded = False
_data_loading = False

def load_data():
    """Load the CSV datasets into pandas DataFrames."""
    global collisions_df, casualties_df, _data_loaded, _data_loading
    if _data_loaded or _data_loading: return
    _data_loading = True
    try:
        if os.path.exists(COLLISIONS_FILE):
            collisions_df = pd.read_csv(COLLISIONS_FILE, low_memory=False)
            if 'date' in collisions_df.columns:
                collisions_df['date'] = pd.to_datetime(collisions_df['date'], format='%Y-%m-%d', errors='coerce')
        else:
            print(f"Warning: Collisions file not found at {COLLISIONS_FILE}", file=sys.stderr)
            
        if os.path.exists(CASUALTIES_FILE):
            casualties_df = pd.read_csv(CASUALTIES_FILE, low_memory=False)
        else:
            print(f"Warning: Casualties file not found at {CASUALTIES_FILE}", file=sys.stderr)
        _data_loaded = True
        print_column_info()
    except Exception as e:
        print(f"Error loading datasets: {e}", file=sys.stderr)
    finally:
        _data_loading = False

def wait_for_data():
    if not _data_loaded and not _data_loading:
        threading.Thread(target=load_data, daemon=True).start()
    while not _data_loaded:
        time.sleep(0.5)

def print_column_info():
    if not collisions_df.empty:
        print(f"Collisions columns: {list(collisions_df.columns)}", file=sys.stderr)
        print(f"Sample local_authority_district values: {collisions_df['local_authority_district'].value_counts().head(5).to_dict()}", file=sys.stderr)
        print(f"Police force distribution:", file=sys.stderr)
        print(collisions_df['police_force'].value_counts().head(5).to_dict(), file=sys.stderr)
        print(f"Total records loaded: {len(collisions_df)}", file=sys.stderr)


def _police_force_from_location_name(location_name: str) -> Optional[int]:
    """Map a free-text city/region name to its STATS19 police_force code."""
    loc = location_name.lower()
    if 'london' in loc:
        return 1
    if 'manchester' in loc:
        return 4
    if 'birmingham' in loc:
        return 5
    if 'liverpool' in loc:
        return 3
    if 'leeds' in loc:
        return 6
    return None


@mcp.tool()
def query_collisions(
    severity: Optional[str] = None,
    local_authority: Optional[str] = None,
    location_name: Optional[str] = None,
    road_class: Optional[str] = None,
    date_from: Optional[str] = None,
    date_to: Optional[str] = None,
    limit: int = 100
) -> List[Dict[str, Any]]:
    """
    Query and filter STATS19 collision records.

    Args:
        severity: Filter by collision severity (e.g. 'Fatal', 'Serious', 'Slight' or '1', '2', '3')
        local_authority: Filter by local authority district
        location_name: Filter by city/region name (e.g. 'London', 'Manchester'). Since
            local_authority_district is stored as a numeric code rather than a text
            name, this resolves the name to its police_force code instead.
        road_class: Filter by first road class
        date_from: Start date in YYYY-MM-DD format
        date_to: End date in YYYY-MM-DD format
        limit: Maximum number of records to return

    Returns:
        List of dictionaries containing filtered collision records.
    """
    wait_for_data()
    if collisions_df.empty:
        return []

    df = collisions_df.copy()

    if severity:
        sev_map = {"fatal": "1", "serious": "2", "slight": "3"}
        sev_val = sev_map.get(severity.lower(), severity.lower())
        df = df[df['collision_severity'].astype(str).str.lower() == sev_val]
    if local_authority:
        mask = pd.Series(False, index=df.index)
        if 'local_authority_district' in df.columns:
            mask = mask | df['local_authority_district'].astype(str).str.contains(local_authority, case=False, na=False)
        if 'local_authority_ons_district' in df.columns:
            mask = mask | df['local_authority_ons_district'].astype(str).str.contains(local_authority, case=False, na=False)
        df = df[mask]
    if location_name and 'police_force' in df.columns:
        force_code = _police_force_from_location_name(location_name)
        if force_code is not None:
            df = df[df['police_force'] == force_code]
        else:
            raise ValueError(f"Unknown location_name: '{location_name}'. Supported locations are: London, Manchester, Birmingham, Liverpool, Leeds.")
    if road_class:
        df = df[df['first_road_class'].astype(str).str.lower() == road_class.lower()]
    if date_from:
        df = df[df['date'] >= pd.to_datetime(date_from)]
    if date_to:
        df = df[df['date'] <= pd.to_datetime(date_to)]
    
    # Format date before returning
    if 'date' in df.columns:
        df['date'] = df['date'].dt.strftime('%Y-%m-%d')
        
    # Replace NaN with empty string
    df = df.fillna("")
    return df.head(limit).to_dict('records')


@mcp.tool()
def query_casualties(
    casualty_type: Optional[str] = None,
    age_min: Optional[int] = None,
    age_max: Optional[int] = None,
    severity: Optional[str] = None,
    limit: int = 100
) -> List[Dict[str, Any]]:
    """
    Query and filter STATS19 casualty records joined to collisions via collision_index.
    
    Args:
        casualty_type: Filter by casualty type (e.g. 'Pedestrian', 'Cyclist')
        age_min: Minimum age of casualty
        age_max: Maximum age of casualty
        severity: Filter by casualty severity
        limit: Maximum number of records to return
        
    Returns:
        List of dictionaries containing filtered casualty records joined to collision context.
    """
    wait_for_data()
    if casualties_df.empty:
        return []

    df = casualties_df.copy()

    if casualty_type and 'casualty_type' in df.columns:
        df = df[df['casualty_type'].astype(str).str.lower() == casualty_type.lower()]
    if severity and 'casualty_severity' in df.columns:
        df = df[df['casualty_severity'].astype(str).str.lower() == severity.lower()]
    if age_min is not None and 'age_of_casualty' in df.columns:
        df = df[pd.to_numeric(df['age_of_casualty'], errors='coerce') >= age_min]
    if age_max is not None and 'age_of_casualty' in df.columns:
        df = df[pd.to_numeric(df['age_of_casualty'], errors='coerce') <= age_max]

    # Join with collision data for context if available
    if not collisions_df.empty and 'collision_index' in df.columns:
        cols_to_join = ['collision_index', 'date', 'location_easting_osgr', 'location_northing_osgr', 'longitude', 'latitude']
        available_cols = [c for c in cols_to_join if c in collisions_df.columns]
        if available_cols:
            df = df.merge(collisions_df[available_cols], on='collision_index', how='left')

    if 'date' in df.columns and pd.api.types.is_datetime64_any_dtype(df['date']):
        df['date'] = df['date'].dt.strftime('%Y-%m-%d')
        
    df = df.fillna("")
    return df.head(limit).to_dict('records')


@mcp.tool()
def get_hotspots(
    local_authority: Optional[str] = None,
    local_authority_name: Optional[str] = None,
    location_name: Optional[str] = None,
    road_class: Optional[str] = None,
    severity: Optional[str] = None,
    min_accidents: int = 5,
    limit: int = 20
) -> List[Dict[str, Any]]:
    """
    Identify accident hotspots based on geographic location and severity.

    Args:
        local_authority: Filter by local authority district
        location_name: Filter by city/region name (e.g. 'London', 'Manchester'). Since
            local_authority_district is stored as a numeric code rather than a text
            name, this resolves the name to its police_force code instead.
        road_class: Filter by first road class
        severity: Filter by collision severity (e.g. 'Fatal', 'Serious', 'Slight' or '1', '2', '3')
        min_accidents: Minimum number of accidents to qualify as a hotspot
        limit: Maximum number of hotspots to return

    Returns:
        List of dictionaries with top location coordinates and severity breakdown.
    """
    wait_for_data()
    if collisions_df.empty:
        return []

    df = collisions_df.copy()

    if local_authority:
        mask = pd.Series(False, index=df.index)
        if 'local_authority_district' in df.columns:
            mask = mask | df['local_authority_district'].astype(str).str.contains(local_authority, case=False, na=False)
        if 'local_authority_ons_district' in df.columns:
            mask = mask | df['local_authority_ons_district'].astype(str).str.contains(local_authority, case=False, na=False)
        df = df[mask]
    if local_authority_name:
        mask = pd.Series(False, index=df.index)
        if 'local_authority_district' in df.columns:
            mask = mask | df['local_authority_district'].astype(str).str.contains(local_authority_name, case=False, na=False)
        if 'local_authority_ons_district' in df.columns:
            mask = mask | df['local_authority_ons_district'].astype(str).str.contains(local_authority_name, case=False, na=False)
        df = df[mask]
    if location_name and 'police_force' in df.columns:
        force_code = _police_force_from_location_name(location_name)
        if force_code is not None:
            df = df[df['police_force'] == force_code]
        else:
            raise ValueError(f"Unknown location_name: '{location_name}'. Supported locations are: London, Manchester, Birmingham, Liverpool, Leeds.")
    if road_class:
        df = df[df['first_road_class'].astype(str).str.lower() == road_class.lower()]
    if severity:
        sev_map = {"fatal": "1", "serious": "2", "slight": "3"}
        sev_val = sev_map.get(severity.lower(), severity.lower())
        df = df[df['collision_severity'].astype(str).str.lower() == sev_val]
        
        # Auto-adjust min_accidents based on rarity of severity if not explicitly very low
        if sev_val == "1":  # Fatal
            min_accidents = min(min_accidents, 2)
        elif sev_val == "2":  # Serious
            min_accidents = min(min_accidents, 3)

    # Need lat/long for hotspots
    if 'latitude' not in df.columns or 'longitude' not in df.columns:
        return []
        
    df = df.dropna(subset=['latitude', 'longitude'])
    
    # Round coordinates to 3 decimal places (approx 110m grid) for clustering
    df['latitude'] = df['latitude'].round(3)
    df['longitude'] = df['longitude'].round(3)
    
    # Calculate total accidents per location
    hotspots = df.groupby(['latitude', 'longitude']).size().reset_index(name='total_accidents')
    
    # Optional severity counts if column exists
    if 'collision_severity' in df.columns:
        severity_counts = pd.crosstab([df['latitude'], df['longitude']], df['collision_severity']).reset_index()
        hotspots = pd.merge(hotspots, severity_counts, on=['latitude', 'longitude'], how='left')
    
    # Filter and sort
    hotspots = hotspots[hotspots['total_accidents'] >= min_accidents]
    hotspots = hotspots.sort_values('total_accidents', ascending=False).head(limit)
    
    hotspots = hotspots.fillna("")
    
    # Ensure all column names are strings before returning (JSON/Pydantic requirement)
    hotspots.columns = hotspots.columns.astype(str)
    
    return hotspots.to_dict('records')


@mcp.tool()
def get_stats_summary(
    local_authority: Optional[str] = None,
    location_name: Optional[str] = None,
    road_class: Optional[str] = None,
    date_from: Optional[str] = None,
    date_to: Optional[str] = None
) -> Dict[str, Any]:
    """
    Generate aggregate statistics for collisions.

    Args:
        local_authority: Filter by local authority district
        location_name: Filter by city/region name (e.g. 'London', 'Manchester'). Since
            local_authority_district is stored as a numeric code rather than a text
            name, this resolves the name to its police_force code instead.
        road_class: Filter by first road class
        date_from: Start date in YYYY-MM-DD format
        date_to: End date in YYYY-MM-DD format

    Returns:
        Dictionary with aggregate counts: total accidents, fatalities, serious, slight.
    """
    wait_for_data()
    if collisions_df.empty:
        return {"total_accidents": 0, "fatalities": 0, "serious": 0, "slight": 0}

    df = collisions_df.copy()

    if local_authority:
        df = df[df['local_authority_district'].astype(str).str.lower() == local_authority.lower()]
    if location_name and 'police_force' in df.columns:
        force_code = _police_force_from_location_name(location_name)
        if force_code is not None:
            df = df[df['police_force'] == force_code]
        else:
            raise ValueError(f"Unknown location_name: '{location_name}'. Supported locations are: London, Manchester, Birmingham, Liverpool, Leeds.")
    if road_class:
        df = df[df['first_road_class'].astype(str).str.lower() == road_class.lower()]
    if date_from:
        df = df[df['date'] >= pd.to_datetime(date_from)]
    if date_to:
        df = df[df['date'] <= pd.to_datetime(date_to)]

    total_accidents = len(df)
    fatalities = 0
    serious = 0
    slight = 0
    
    if 'collision_severity' in df.columns:
        sev_counts = df['collision_severity'].astype(str).str.lower().value_counts().to_dict()
        
        # Datasets often use either string descriptions or numeric codes (1=Fatal, 2=Serious, 3=Slight)
        fatalities = sev_counts.get('fatal', sev_counts.get('1', 0))
        serious = sev_counts.get('serious', sev_counts.get('2', 0))
        slight = sev_counts.get('slight', sev_counts.get('3', 0))

    return {
        "total_accidents": total_accidents,
        "fatalities": fatalities,
        "serious": serious,
        "slight": slight
    }


if __name__ == "__main__":
    # Start background loading thread
    threading.Thread(target=load_data, daemon=True).start()
    # Start the MCP server over stdio transport
    mcp.run()
