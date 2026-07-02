# CLAUDE.md — Claude Code Rules for Veera Frontend

This file is read by Claude Code when working on the Veera React/TypeScript frontend. It supplements AGENTS.md with frontend-specific rules.

Read AGENTS.md first. This file only adds to it.

---

## What Claude Code Works On

Claude Code handles the frontend only:
- frontend/src/components/
- frontend/src/hooks/
- frontend/src/lib/
- frontend/src/App.tsx
- frontend/index.html
- frontend/vite.config.ts
- frontend/tailwind.config.ts

Claude Code does not touch agents/, tools/, skills/, or evals/.

---

## Tech Stack

React 18 with TypeScript (strict mode)
Vite as build tool
Tailwind CSS for all styling
Leaflet.js via react-leaflet for the map
Recharts for all data charts
Axios for API calls

---

## Component Rules

One component per file. File name must match the component name.
All components are functional. No class components.
All props must have TypeScript interfaces defined in the same file, above the component.
No inline styles. Tailwind classes only.
No hardcoded data in components. All data comes through props or from lib/api.ts.

---

## Design System

See skills/dashboard-ui/SKILL.md for the complete colour system, typography, and component behaviour rules.

Background: #0a1628
Primary brand: #16425B (Yale Blue)
Interactive: #3A7CA5 (Steel Blue)
Accent: #81C3D7 (Sky Blue)
Text primary: #f0f4f8
Fonts: Revista Black (headings/wordmark), Aromatica Regular (body)
Noise gradient applied to all surfaces at 0.03-0.06 opacity

Severity colours:
Fatal: #ef4444
Serious: #f97316
Slight: #eab308

---

## API Layer

All calls to the ADK backend live in frontend/src/lib/api.ts only.
Backend runs on localhost:8000 in development.
Use VITE_API_URL environment variable for the base URL.
Main query endpoint: POST /query with body { query: string }
Define all response types in frontend/src/lib/types.ts
Handle loading, error, and empty states in every component that fetches data.

---

## TypeScript Rules

Strict mode is on. No implicit any.
Define types for all API response shapes in types.ts.
Use type for object shapes, interface for component props.

---

## File Naming

Components: PascalCase — QueryInput.tsx, MapPanel.tsx, InsightCard.tsx
Hooks: camelCase with use prefix — useVeeraQuery.ts
Utilities: camelCase — formatSeverity.ts
Types: types.ts in lib/

---

## What Not to Do

Do not fetch data directly in components.
Do not use localStorage or sessionStorage.
Do not use default Leaflet pin icons — always use circle markers with severity colours.
Do not add animations that delay data appearing.
Do not add navigation, settings, or UI that reduces the data area.
