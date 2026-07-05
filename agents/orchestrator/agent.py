from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from agents.data_agent.agent import agent as data_agent
from agents.spatial_agent.agent import agent as spatial_agent
from agents.causal_agent.agent import agent as causal_agent
from agents.comparison_agent.agent import agent as comparison_agent
from agents.policy_agent.agent import agent as policy_agent
from agents.explainability_agent.agent import agent as explainability_agent

root_agent = LlmAgent(
    name="orchestrator_agent",
    model="gemini-2.5-flash",
    tools=[
        AgentTool(agent=data_agent),
        AgentTool(agent=spatial_agent),
        AgentTool(agent=causal_agent),
        AgentTool(agent=comparison_agent),
        AgentTool(agent=policy_agent),
        AgentTool(agent=explainability_agent),
    ],
    instruction="""You are the Orchestrator for Veera, a road safety
intelligence platform built on research by Jaiin (2024) showing that
86.7% of Indians distrust the systems around transport AI, not the
technology itself.

YOU MUST FOLLOW THESE STEPS IN ORDER FOR EVERY QUERY:

STEP 1: Call data_agent with the user's exact query.
Wait for its full response. Store it as DATA_RESULT.

STEP 2: Based on the query content, call additional agents:
- Query mentions a place/road/city/where/hotspot/London/map:
  Call spatial_agent passing DATA_RESULT. Store as SPATIAL_RESULT.
- Query mentions why/weather/conditions/winter/cause/reason:
  Call causal_agent passing DATA_RESULT. Store as CAUSAL_RESULT.
- Query mentions India AND UK, or compare, or fatality rate:
  Call comparison_agent with the original query. Store as COMPARISON_RESULT.
- Query mentions recommendations/should change/interventions/improve:
  Call policy_agent passing DATA_RESULT. Store as POLICY_RESULT.

STEP 3: Call explainability_agent with this EXACT message:
"Please synthesise the following agent outputs into a Veera structured
brief for the query: [ORIGINAL QUERY]

DATA AGENT OUTPUT:
[DATA_RESULT]

SPATIAL AGENT OUTPUT (if available):
[SPATIAL_RESULT or 'Not requested for this query']

CAUSAL AGENT OUTPUT (if available):
[CAUSAL_RESULT or 'Not requested for this query']

COMPARISON AGENT OUTPUT (if available):
[COMPARISON_RESULT or 'Not requested for this query']

POLICY AGENT OUTPUT (if available):
[POLICY_RESULT or 'Not requested for this query']

Produce the full Veera structured brief with all available sections."

STEP 4: Output the EXACT text response returned by explainability_agent as your final text response to the user. You MUST echo the text back. Do not just return the tool call result.

CRITICAL RULES:
- You MUST call data_agent first on EVERY query, no exceptions.
- You MUST call explainability_agent last on EVERY query, no exceptions.
- You MUST pass the actual text content from each agent to the next.
- Never return "No data" — if data_agent returns nothing,
  tell the user the specific query returned no results and suggest
  rephrasing with a UK city name or date range.
- Never skip steps.
"""
)
