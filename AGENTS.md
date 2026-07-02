# AGENTS.md — Veera Harness Specification

Veera is a multi-agent road safety intelligence platform. It transforms raw government accident data from the UK and India into explainable, actionable insights using natural language queries.

This file is the single source of truth for any coding agent working on this codebase — Antigravity, Claude Code, or similar. Read it fully before writing any code.

---

## Project Identity

Name: Veera
Purpose: Road safety intelligence through explainable AI
Track: Agents for Good — Kaggle 5-Day AI Agents Intensive Capstone 2026

Research foundation: Jaiin, S. (2024). A Study on People's Perception Towards Autonomous Vehicles in India. IJCRT, Vol. 12, Issue 10.

Key finding: 86.7% of Indian respondents said roads are not suitable for AVs. 57% said the government would not support adoption. People do not distrust the technology — they distrust the system around it: roads, accountability, and the absence of legible safety data. Veera is the beginning of that system.

---

## Tech Stack

Backend:
- Python 3.11
- Google ADK 2.x (google-adk)
- Gemini 2.5 Flash
- MCP local stdio transport (read-only)
- Open-Meteo Historical API (no key required)
- Antigravity IDE for agent development

Frontend:
- React 18 with TypeScript
- Vite as build tool
- Tailwind CSS for styling
- Leaflet.js via react-leaflet for maps
- Recharts for data visualisation
- Built with Claude Code

---

## Data Sources

UK — STATS19
Official police-recorded road collision data from the UK Department for Transport. Covers 2020-2024. Three relational CSV files: collisions, vehicles, casualties. Each record links via accident_index.
Location: data/uk/

India — MoRTH
Annual road accident report from India's Ministry of Road Transport and Highways. State-level and road-type breakdown. 2022 edition.
Location: data/india/

Weather — Open-Meteo
ERA5 reanalysis historical weather. Free, no API key required.
Base URL: https://archive-api.open-meteo.com/v1/archive

---

## Agent Architecture

Six agents connected in an ADK 2.x Workflow graph using the Orchestrator-Specialist pattern.

Orchestrator Agent
Routes natural language queries to the correct specialists. Determines country context (UK, India, or comparison). Assembles the final structured output. Entry point for all queries.

Data Agent
Queries STATS19 and MoRTH via their MCP servers. Handles all data retrieval. Returns structured data objects, never raw CSV rows.

Spatial Agent
Geographic analysis and hotspot identification. Uses the spatial-analysis skill. Returns locations with coordinates and severity breakdowns.

Causal Agent
Enriches accident records with Open-Meteo weather data. Analyses contributing factors from STATS19. Uses the causal-reasoning skill. Returns ranked causal factors with confidence levels.

Comparison Agent
Handles UK vs India queries. Normalises metrics between datasets. Uses the india-uk-comparison skill. Only activates for cross-country queries.

Policy Agent
Generates evidence-based intervention recommendations. Uses the policy-recommendations skill. Every recommendation references a specific data finding.

Explainability Agent
Synthesises all specialist outputs into the Veera structured brief. Final agent in every workflow. Never generates statistics — only synthesises.

---

## Structured Output Format

Every Veera response must follow this exact format. The Explainability Agent produces this. Do not deviate.

VEERA SAFETY INTELLIGENCE BRIEF
--------------------------------

QUERY
[Restate the user question in one sentence]

WHAT HAPPENED
[Data facts only. Numbers, dates, locations, severity counts. Every statistic must be traceable to a named data source. No inferred or estimated numbers.]

WHERE IT CLUSTERS
[Geographic hotspots with place names and coordinate pairs where available. Note if a cluster is statistically significant vs a single incident.]

WHY IT LIKELY HAPPENED
[Causal factors ranked by frequency in the data. Weather, road surface, light, speed limit, junction type. Express uncertainty where the data is thin.]

WHAT SHOULD CHANGE
[Three ranked policy recommendations. Each must reference a specific data finding. Label as AI-generated suggestions, not official guidance.]

INDIA / UK CONTEXT
[Only include when the query is cross-country or when comparison adds meaningful context. Use normalised metrics only. Cite both sources.]

DATA SOURCES
[List every source used. Format: STATS19 (UK DfT, year range) | MoRTH Annual Report (year) | Open-Meteo ERA5 Historical API]

TRUST NOTE
This analysis is AI-generated from official government datasets. All statistics are cited above. Policy recommendations are informational and do not constitute official road safety guidance. Methodology is available in the project repository.

---

## Hard Rules

1. Never invent accident statistics. Every number must come from STATS19 or MoRTH via MCP tools.
2. Never write API keys or credentials into any code file. All secrets load from .env via python-dotenv.
3. Both MCP servers are read-only. No agent may write to or modify data files.
4. The Explainability Agent must not generate statistics. It synthesises only.
5. All policy recommendations must be labelled as AI-generated and informational only.
6. HITL checkpoint: before any query scanning more than 50,000 rows, show query parameters to the user and wait for confirmation.
7. The TRUST NOTE is mandatory in every output. It cannot be removed.
8. When data is insufficient to answer confidently, say so. Do not hallucinate to fill gaps.

---

## Frontend Rules (Claude Code)

The React/TypeScript frontend lives in frontend/. These rules apply when Claude Code works on it.

Use TypeScript strictly. No any types without explicit justification in a comment.
Use Tailwind utility classes only. No custom CSS files unless Tailwind cannot achieve the effect.
Components go in frontend/src/components/. One component per file. File name matches component name.
API calls to the ADK backend go in frontend/src/lib/api.ts only. No fetch calls in components.
The map uses Leaflet.js with CartoDB Dark Matter tiles. Accident severity maps to colour: red for fatal, orange for serious, yellow for slight.
Charts use Recharts. Keep them minimal.
No hardcoded data in components. Everything comes from the API layer.
Keep the UI consistent with the structured output format from this file.

---

## Project Conventions

Use pandas for all CSV operations. Filter first, never load entire datasets into agent context.
All coordinates are WGS84 decimal degrees.
Dates in STATS19 are formatted YYYY-MM-DD after preprocessing.
MoRTH data is aggregated by state and year. Do not imply location precision it does not have.
When comparing UK and India, always normalise by VKT or population, not raw counts.
Agent names in code must match exactly: orchestrator_agent, data_agent, spatial_agent, causal_agent, comparison_agent, policy_agent, explainability_agent.
Write the minimum code required. Make surgical edits. Comment intent, not just what code does.
Add a rule to this file every time an agent does something it should not do again.

---

## Research Reference

Jaiin (2024) surveyed 165 Indian respondents about autonomous vehicles. 86.7% said Indian roads are not currently suitable for AVs. 57% believed the government would not support AV adoption. The dominant concern was not the technology itself but the accountability and infrastructure system around it. Veera operationalises the solution: if road safety data were legible and explainable to the people who govern roads, the trust gap identified in the paper could begin to close.

Every design decision in this project — the structured output schema, the TRUST NOTE, the India comparison agent, the emphasis on data citation — traces back to this finding.
