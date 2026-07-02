# Veera — Project Overview

Road Safety Intelligence Through Explainable AI

---

## The Problem

Every day in India, 400 people die on roads. In the UK, 1,700 people die annually. Governments publish this data. It sits in spreadsheets. Nobody acts on it fast enough because nobody can understand it fast enough.

In 2023, I surveyed 165 people across India about autonomous vehicles and published the findings in IJCRT (Vol. 12, Issue 10, October 2024). The central finding: 86.7% of respondents said Indian roads are not currently suitable for AVs. 57% said the government would not support adoption. People were not distrustful of the technology — they were distrustful of the system around it: roads, accountability, and the absence of legible safety data.

Veera is the beginning of that system.

---

## What Veera Does

Veera is a multi-agent road safety intelligence platform. You type a natural language question. Six specialist AI agents query official UK and Indian government accident data, enrich it with historical weather, and return a structured plain-English brief: not just what happened, but where, why, and what should change.

Example queries:
- What are the most dangerous roads for cyclists in London?
- Why does the A316 have high accident rates in winter?
- How does India's road fatality rate compare to the UK's?
- What interventions would most reduce rural road fatalities?

---

## Architecture Summary

Six agents on Google ADK 2.x — Orchestrator-Specialist Workflow pattern.

Orchestrator — routes queries and assembles final output
Data Agent — queries UK and India data via read-only MCP servers
Spatial Agent — geographic hotspot analysis
Causal Agent — weather and environmental factor enrichment via Open-Meteo
Comparison Agent — normalised UK vs India metrics
Policy Agent — evidence-based intervention recommendations
Explainability Agent — synthesises everything into the Veera structured brief

Frontend: React 18 + TypeScript + Vite + Tailwind. Bold branded dark dashboard with CartoDB Dark Matter map, noise texture throughout, Revista Black + Aromatica typography.

---

## Data

UK: STATS19 — UK DfT, 2020-2024, 300,000+ collisions
India: MoRTH Annual Report 2022 — state-level road accident statistics
Weather: Open-Meteo ERA5 Historical API — free, no key required

---

## Research Connection

Jaiin, S. (2024). A Study on People's Perception Towards Autonomous Vehicles in India. IJCRT, Vol. 12, Issue 10, October 2024.

Finding: Indians are open to transport technology but require demonstrated reliability in road systems first. Veera makes that demonstration possible.

---

## Navigation

Agent and backend rules: AGENTS.md
Antigravity rules: GEMINI.md
Claude Code frontend rules: CLAUDE.md
Full setup and deployment: README.md
Skill documentation: skills/[name]/SKILL.md

---

## Capstone Context

Built for the Kaggle 5-Day AI Agents Intensive Vibe Coding Course with Google (June 2026).
Track: Agents for Good
Deadline: July 7, 2026

Author: Ssuhaan Jaiin — BSc Computer Science, King's College London — ssuhaan.dev
