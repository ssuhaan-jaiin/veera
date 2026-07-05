import os
import sys
import pandas as pd
from typing import Any, Dict, List, Optional, Union
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("morth_server")

# File paths with fallbacks
MORTH_2022_FILE = os.getenv("MORTH_2022_PATH", "data/india/morth_2022_summary.csv")
MORTH_2023_FILE = os.getenv("MORTH_2023_PATH", "data/india/morth_2023_summary.csv")

import threading
import time

# Global data store
morth_data: Dict[int, pd.DataFrame] = {
    2022: pd.DataFrame(),
    2023: pd.DataFrame()
}
_data_loaded = False
_data_loading = False

def load_data():
    """Load the MoRTH CSV datasets into the global store."""
    global _data_loaded, _data_loading
    if _data_loaded or _data_loading: return
    _data_loading = True
    try:
        if os.path.exists(MORTH_2022_FILE):
            morth_data[2022] = pd.read_csv(MORTH_2022_FILE)
        else:
            print(f"Warning: 2022 data not found at {MORTH_2022_FILE}", file=sys.stderr)
            
        if os.path.exists(MORTH_2023_FILE):
            morth_data[2023] = pd.read_csv(MORTH_2023_FILE)
        else:
            print(f"Warning: 2023 data not found at {MORTH_2023_FILE}", file=sys.stderr)
        _data_loaded = True
    except Exception as e:
        print(f"Error loading MoRTH datasets: {e}", file=sys.stderr)
    finally:
        _data_loading = False

def wait_for_data():
    if not _data_loaded and not _data_loading:
        threading.Thread(target=load_data, daemon=True).start()
    while not _data_loaded:
        time.sleep(0.5)

def _validate_year(year: Optional[int]) -> int:
    """Validate year input, defaulting to 2023."""
    if year is None:
        return 2023
    year_int = int(year)
    if year_int not in [2022, 2023]:
        raise ValueError(f"Invalid year: {year_int}. Only 2022 and 2023 are supported.")
    return year_int

def _get_filtered_data(year: int, state: Optional[str] = None) -> pd.DataFrame:
    """Helper to get data filtered by state for a specific year."""
    df = morth_data.get(year, pd.DataFrame()).copy()
    if df.empty:
        return df
        
    if state:
        df = df[df['state'].astype(str).str.lower() == state.lower()]
    return df

def _aggregate_totals(df: pd.DataFrame) -> Dict[str, Any]:
    """Helper to sum accident, fatality, and injury totals."""
    if df.empty:
        return {"total_accidents": 0, "total_fatalities": 0, "total_injuries": 0}
        
    return {
        "total_accidents": int(df['total_accidents'].sum()),
        "total_fatalities": int(df['total_fatalities'].sum()),
        "total_injuries": int(df['total_injuries'].sum())
    }


@mcp.tool()
def query_india_state(state: Optional[str] = None, year: Optional[int] = None) -> List[Dict[str, Any]]:
    """
    Query MoRTH accident data for a given state or all states.
    
    Args:
        state: State name to filter by. If None, returns data for all states.
        year: Year to query (2022 or 2023). Defaults to 2023.
        
    Returns:
        List of dictionaries containing state-level accident data.
    """
    wait_for_data()
    valid_year = _validate_year(year)
    df = _get_filtered_data(valid_year, state)
    
    if df.empty:
        return []
        
    df = df.fillna("")
    return df.to_dict('records')


@mcp.tool()
def get_india_summary(year: Optional[int] = None) -> Dict[str, Any]:
    """
    Get national aggregate totals for accidents, fatalities, and injuries.
    
    Args:
        year: Year to query (2022 or 2023). Defaults to 2023.
        
    Returns:
        Dictionary containing national total_accidents, total_fatalities, and total_injuries.
    """
    wait_for_data()
    valid_year = _validate_year(year)
    df = _get_filtered_data(valid_year)
    return _aggregate_totals(df)


@mcp.tool()
def compare_road_types(state: Optional[str] = None, year: Optional[int] = None) -> Dict[str, Any]:
    """
    Get a breakdown of accidents and fatalities by road type (National Highway, State Highway, Other).
    
    Args:
        state: State name to filter by. If None, returns national totals.
        year: Year to query (2022 or 2023). Defaults to 2023.
        
    Returns:
        Dictionary with a breakdown by road type.
    """
    wait_for_data()
    valid_year = _validate_year(year)
    df = _get_filtered_data(valid_year, state)
    
    if df.empty:
        return {
            "national_highway": {"accidents": 0, "fatalities": 0},
            "state_highway": {"accidents": 0, "fatalities": 0},
            "other": {"accidents": 0, "fatalities": 0}
        }
        
    return {
        "national_highway": {
            "accidents": int(df['nh_accidents'].sum()),
            "fatalities": int(df['nh_fatalities'].sum())
        },
        "state_highway": {
            "accidents": int(df['sh_accidents'].sum()),
            "fatalities": int(df['sh_fatalities'].sum())
        },
        "other": {
            "accidents": int(df['other_accidents'].sum()),
            "fatalities": int(df['other_fatalities'].sum())
        }
    }


@mcp.tool()
def compare_years(state: Optional[str] = None) -> Dict[str, Any]:
    """
    Compare accident, fatality, and injury totals between 2022 and 2023.
    
    Args:
        state: State name to filter by. If None, compares national totals.
        
    Returns:
        Dictionary with data for both 2022 and 2023 to facilitate comparison.
    """
    wait_for_data()
    df_2022 = _get_filtered_data(2022, state)
    df_2023 = _get_filtered_data(2023, state)
    
    return {
        "2022": _aggregate_totals(df_2022),
        "2023": _aggregate_totals(df_2023)
    }


if __name__ == "__main__":
    # Start background loading thread
    threading.Thread(target=load_data, daemon=True).start()
    # Start the MCP server over stdio transport
    mcp.run()
