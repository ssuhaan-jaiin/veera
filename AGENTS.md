# Veera Architecture & Technical Specification

Veera is a multi-agent road safety intelligence platform. It transforms raw government accident data from the UK and India into explainable, actionable insights using natural language queries.

---

## Project Identity

- **Name**: Veera
- **Purpose**: Road safety intelligence through explainable AI
- **Track**: Agents for Good — Kaggle 5-Day AI Agents Intensive Capstone 2026
- **Research foundation**: Jaiin, S. (2024). A Study on People's Perception Towards Autonomous Vehicles in India. IJCRT, Vol. 12, Issue 10.
- **Key finding**: 86.7% of Indian respondents said roads are not suitable for AVs. 57% said the government would not support adoption. People do not distrust the technology — they distrust the system around it: roads, accountability, and the absence of legible safety data. Veera is the beginning of that system.

---

## Tech Stack

**Backend**:
- Python 3.11
- Google ADK 2.x (google-adk)
- Gemini 2.5 Flash
- MCP local stdio transport (read-only)
- Open-Meteo Historical API (no key required)

**Frontend**:
- React 18 with TypeScript
- Vite as build tool
- Tailwind CSS for styling
- Leaflet.js via react-leaflet for maps
- Recharts for data visualisation

---

## Data Sources

- **UK — STATS19**: Official police-recorded road collision data from the UK Department for Transport. Covers 2020-2024. Three relational CSV files: collisions, vehicles, casualties. Each record links via accident_index. (Location: `data/uk/`)
- **India — MoRTH**: Annual road accident report from India's Ministry of Road Transport and Highways. State-level and road-type breakdown. 2022 edition. (Location: `data/india/`)
- **Weather — Open-Meteo**: ERA5 reanalysis historical weather. Free, no API key required. Base URL: `https://archive-api.open-meteo.com/v1/archive`

---

## Agent Architecture

Six agents connected in an ADK 2.x Workflow graph using the Orchestrator-Specialist pattern.

- **Orchestrator Agent**: Routes natural language queries to the correct specialists. Determines country context (UK, India, or comparison). Assembles the final structured output. Entry point for all queries.
- **Data Agent**: Queries STATS19 and MoRTH via their MCP servers. Handles all data retrieval. Returns structured data objects, never raw CSV rows.
- **Spatial Agent**: Geographic analysis and hotspot identification. Returns locations with coordinates and severity breakdowns.
- **Causal Agent**: Enriches accident records with Open-Meteo weather data. Analyses contributing factors from STATS19. Returns ranked causal factors with confidence levels.
- **Comparison Agent**: Handles UK vs India queries. Normalises metrics between datasets. Only activates for cross-country queries.
- **Policy Agent**: Generates evidence-based intervention recommendations. Every recommendation references a specific data finding.
- **Explainability Agent**: Synthesises all specialist outputs into the Veera structured brief. Final agent in every workflow. Never generates statistics — only synthesises.

---

## Structured Output Format

Every Veera response follows this exact format. The Explainability Agent is responsible for producing this schema:

**VEERA SAFETY INTELLIGENCE BRIEF**
--------------------------------

**QUERY**
[Restate the user question in one sentence]

**WHAT HAPPENED**
[Data facts only. Numbers, dates, locations, severity counts. Every statistic is traceable to a named data source.]

**WHERE IT CLUSTERS**
[Geographic hotspots with place names and coordinate pairs where available.]

**WHY IT LIKELY HAPPENED**
[Causal factors ranked by frequency in the data: Weather, road surface, light, speed limit, junction type.]

**WHAT SHOULD CHANGE**
[Three ranked policy recommendations referencing specific data findings. Labelled as AI-generated suggestions.]

**INDIA / UK CONTEXT**
[Only included when the query is cross-country or when comparison adds meaningful context. Normalised metrics used.]

**DATA SOURCES**
[List every source used. Format: STATS19 (UK DfT, year range) | MoRTH Annual Report (year) | Open-Meteo ERA5 Historical API]

**TRUST NOTE**
This analysis is AI-generated from official government datasets. All statistics are cited above. Policy recommendations are informational and do not constitute official road safety guidance. Methodology is available in the project repository.
