# GEMINI.md — Antigravity Agent Rules

This file is read by Antigravity IDE when working on the Veera backend. It supplements AGENTS.md with Antigravity-specific behaviour rules.

Read AGENTS.md first. This file only adds to it.

---

## What Antigravity Works On

Antigravity handles the ADK backend only:
- agents/ — all six agent definitions
- tools/ — the two MCP servers
- skills/ — all SKILL.md files
- evals/ — the evaluation test suite

Antigravity does not touch the frontend/ directory. That is Claude Code's domain.

---

## ADK Version

Use google-adk 2.x throughout. Import from google.adk. If unsure of the correct import path, check the installed package before writing code.

---

## MCP Server Rules

Both MCP servers use stdio transport. They run as local background subprocesses.

stats19_mcp.py exposes UK STATS19 data. Read-only. The server must never write to, modify, or delete any file in data/uk/.

morth_mcp.py exposes India MoRTH data. Read-only. The server must never write to, modify, or delete any file in data/india/.

When building MCP tool functions, write the docstring before the function body. The docstring must describe what the tool returns and in what format. ADK uses docstrings to understand tools.

---

## Skill Loading

Skills in the skills/ directory load dynamically when the agent's task matches the skill description. Do not embed skill content into agent system prompts directly.

When writing a new SKILL.md file, the description field in the frontmatter must be a single sentence that precisely describes when the skill should load. Vague descriptions cause incorrect skill triggering.

---

## Eval Workflow

Run evals with:
adk eval agents/ evals/test_queries.json

When an eval fails, diagnose the root cause before changing any agent instruction. The failure is almost always one of: wrong tool called, tool returned unexpected format, or Explainability Agent synthesised incorrectly. Fix the specific component.

---

## Model

Use gemini-2.5-flash for all agents. Do not upgrade to a larger model to fix reasoning failures — fix the harness first.

---

## Deployment

Deploy via Agents CLI following the Day 5 course workflow:
uvx google-agents-cli setup

Then instruct Antigravity to deploy Veera to Cloud Run with observability enabled. Confirm the public URL works without login before copying it to the Kaggle submission.
