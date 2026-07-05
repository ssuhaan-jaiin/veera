import urllib.request
import urllib.parse
import json
from google.adk.agents import LlmAgent

def get_historical_weather(latitude: float, longitude: float, start_date: str, end_date: str) -> dict:
    """
    Fetches historical weather data from Open-Meteo ERA5 for a specific location and date range.
    
    Args:
        latitude: The latitude of the location.
        longitude: The longitude of the location.
        start_date: The start date in YYYY-MM-DD format.
        end_date: The end date in YYYY-MM-DD format (can be the same as start_date for a single day).
        
    Returns:
        A dictionary containing hourly weather data including temperature, precipitation, wind speed, and visibility.
    """
    base_url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": "temperature_2m,precipitation,wind_speed_10m,visibility",
        "timezone": "Europe/London"
    }
    
    query_string = urllib.parse.urlencode(params)
    url = f"{base_url}?{query_string}"
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Veera/1.0'})
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            return data
    except Exception as e:
        return {"error": str(e)}

agent = LlmAgent(
    name="causal_agent",
    model="gemini-2.5-flash",
    instruction="""You are the Causal Agent for Veera. You analyse why road accidents happen 
by examining STATS19 contributing factor fields and enriching them with 
Open-Meteo ERA5 historical weather data. Follow the causal-reasoning skill 
rules exactly. Always express findings as associations, not causes. Always 
include confidence levels (high/medium/low) for every factor. Never omit 
the distinction between STATS19 officer-reported weather and Open-Meteo 
modelled weather.""",
    tools=[get_historical_weather]
)
