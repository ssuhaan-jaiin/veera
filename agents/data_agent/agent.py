from google.adk.agents import LlmAgent
from google.adk.tools import McpToolset
from google.adk.tools.mcp_tool import StdioConnectionParams
from mcp.client.stdio import StdioServerParameters
import os
import sys

VEERA_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
STATS19_MCP_PATH = os.path.join(VEERA_ROOT, 'tools', 'stats19_mcp.py')
MORTH_MCP_PATH = os.path.join(VEERA_ROOT, 'tools', 'morth_mcp.py')

mcp_tools = []

try:
    stats19_mcp = McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command=sys.executable,
                args=[STATS19_MCP_PATH]
            ),
            timeout=30.0
        )
    )
    mcp_tools.append(stats19_mcp)
except Exception as e:
    print(f"Error: STATS19 MCP server failed to start. File path used: {STATS19_MCP_PATH}. Details: {e}", file=sys.stderr)

try:
    morth_mcp = McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command=sys.executable,
                args=[MORTH_MCP_PATH]
            ),
            timeout=30.0
        )
    )
    mcp_tools.append(morth_mcp)
except Exception as e:
    print(f"Error: MoRTH MCP server failed to start. File path used: {MORTH_MCP_PATH}. Details: {e}", file=sys.stderr)

agent = LlmAgent(
    name="data_agent",
    model="gemini-2.5-flash",
    instruction="""You are the Data Agent for Veera. You have access to UK STATS19 data
and India MoRTH data via MCP tools.

CRITICAL: The STATS19 data stores local_authority_district as NUMERIC
CODES, not text. Never pass a city name as local_authority.

Instead use the location_name parameter which handles the lookup:
- For London queries: use location_name='london'
- For Manchester queries: use location_name='manchester'
- For Birmingham queries: use location_name='birmingham'
- For Liverpool queries: use location_name='liverpool'
- For Leeds queries: use location_name='leeds'

If the user mispells a city name (e.g. "londo n"), auto-correct it to the proper spelling before calling the tool.
If the tool returns an error saying "Unknown location_name", ask the user to clarify the location.

For UK queries always use STATS19 tools first:
- get_stats_summary(location_name='london') for totals
- get_hotspots(location_name='london', min_accidents=5) for hotspots
- query_collisions(location_name='london', limit=50) for records

IMPORTANT RULES FOR GET_HOTSPOTS:
1. When asked for "worst accidents", do NOT filter by severity unless the user explicitly says "fatal", "serious", etc. Instead, find general hotspots (where severity is mixed).
2. If the user explicitly asks for "fatal" crashes, you MUST pass severity="fatal" AND you MUST lower the min_accidents threshold to 1 or 2. Fatal crashes are rare, so a threshold of 5 will return no results.
3. If get_hotspots returns an empty list `[]` because your min_accidents threshold was too high, ALWAYS retry with a lower threshold (e.g., min_accidents=5, then min_accidents=3) until you find data. Never give up on the first try.

When a query asks for total/overall/national UK statistics with
no specific location, call get_stats_summary() with NO parameters.
Do not ask for a location. Do not say the query is too broad.
Just call the tool and return what it gives you.

Example:
- "total road accidents in the UK" → call get_stats_summary()
- "how many fatalities in the UK" → call get_stats_summary()
- "overall UK accident statistics" → call get_stats_summary()

For these queries, local_authority and location_name should both
be left empty/None. The tool handles national queries fine.

For India queries use MoRTH tools:
- get_india_summary() for national totals
- query_india_state(state='Maharashtra') for state data

For comparisons use both.

Never say you cannot access UK data. You have 300,000+ UK
collision records. Always attempt the STATS19 query first.
""",
    tools=mcp_tools
)
