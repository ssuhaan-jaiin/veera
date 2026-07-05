# Veera — Road Safety Intelligence

Road Safety Intelligence Through Explainable AI.

## The Problem

Every day in India, 400 people die on roads. In the UK, 1,700 people die annually. Governments publish this data. It sits in spreadsheets. Nobody acts on it fast enough because nobody can understand it fast enough.

In 2023, I surveyed 165 people across India about autonomous vehicles and published the findings in IJCRT (Vol. 12, Issue 10, October 2024). The central finding: 86.7% of respondents said Indian roads are not currently suitable for AVs. 57% said the government would not support adoption. People were not distrustful of the technology — they were distrustful of the system around it: roads, accountability, and the absence of legible safety data.

Veera is the beginning of that system.

## What Veera Does

Veera is a multi-agent road safety intelligence platform. You type a natural language question. Six specialist AI agents query official UK and Indian government accident data, enrich it with historical weather, and return a structured plain-English brief: not just what happened, but where, why, and what should change.

Example queries:
- What are the most dangerous roads for cyclists in London?
- Why does the A316 have high accident rates in winter?
- How does India's road fatality rate compare to the UK's?
- What interventions would most reduce rural road fatalities?

## Architecture Summary

Built on the Google ADK 2.x framework, Veera uses an Orchestrator-Specialist Workflow pattern.

- **Orchestrator Agent**: Routes queries and assembles the final output.
- **Data Agent**: Queries UK and India data via read-only MCP servers.
- **Spatial Agent**: Conducts geographic hotspot analysis.
- **Causal Agent**: Enriches data with Open-Meteo weather and environmental factors.
- **Comparison Agent**: Provides normalised UK vs India metrics.
- **Policy Agent**: Suggests evidence-based intervention recommendations.
- **Explainability Agent**: Synthesises everything into the Veera structured brief.

**Frontend**: React 18 + TypeScript + Vite + Tailwind. Features a bold branded dark dashboard with CartoDB Dark Matter map.

## Data Sources

- **UK**: STATS19 — UK DfT, 2020-2024, 300,000+ collisions
- **India**: MoRTH Annual Report 2022 — state-level road accident statistics
- **Weather**: Open-Meteo ERA5 Historical API — free, no key required

## Capstone Context

Built for the Kaggle 5-Day AI Agents Intensive Vibe Coding Course with Google (June 2026).
- **Track**: Agents for Good
- **Deadline**: July 7, 2026
- **Author**: Ssuhaan Jaiin — BSc Computer Science, King's College London — [ssuhaan.dev](https://ssuhaan.dev)

## Local Setup

### Backend (ADK Web Server)
1. Ensure you have Python 3.11+ installed.
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the ADK web server:
   ```bash
   adk web agents/orchestrator/
   ```

### Frontend (React/Vite)
1. Open a new terminal.
2. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
3. Install dependencies and start the Vite development server:
   ```bash
   npm install
   npm run dev
   ```
4. Access the web interface at the provided localhost URL.
