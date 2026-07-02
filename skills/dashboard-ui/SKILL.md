---
name: dashboard-ui
description: Guides UI generation and frontend decisions for the Veera React/TypeScript dashboard. Use when building, modifying, or reviewing any part of the frontend interface in the frontend/ directory.
---

# Dashboard UI Skill

This skill defines the complete visual identity and component behaviour for the Veera dashboard. Read CLAUDE.md first for hard technical rules. This skill governs design, layout, and UX decisions.

Veera is a bold, branded road safety intelligence product. It should feel like a real startup product — not a student project or a generic analytics template.

---

## When This Skill Loads

Building or modifying React components in frontend/src/components/
Making layout or styling decisions
Deciding how to display Veera structured output on screen
Handling map markers, chart colours, or data visualisation
Reviewing or iterating on the dashboard appearance
Asking about fonts, colours, spacing, or visual direction

---

## Colour System

Background base: #0a1628
Surface (cards, panels): #0f1f38
Surface raised (modals, floating elements): #162840
Border: #1e3a52
Border subtle: #152232

Yale Blue (primary brand): #16425B
Baltic Blue (secondary): #2F6690
Steel Blue (interactive): #3A7CA5
Sky Blue (accent, highlights): #81C3D7
Dust Grey (muted text): #D9DCD6

Text primary: #f0f4f8
Text secondary: #94a3b8
Text muted: #D9DCD6

Severity colours — use consistently everywhere:
Fatal: #ef4444
Serious: #f97316
Slight: #eab308

---

## Noise Gradient

Apply to every surface throughout the dashboard — background, cards, top bar, all panels.

Use an SVG feTurbulence filter or a noise.png at 3-5% opacity as a pseudo-element overlay on every surface. Opacity between 0.03 and 0.06. Must never obscure text or data.

CSS approach:
.noise::after {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url('/noise.png');
  opacity: 0.04;
  pointer-events: none;
  border-radius: inherit;
}

Apply the noise class to every card, panel, the top bar, and the page background.

---

## Typography

Headline font: Revista Black — wordmark, panel section labels
Body font: Aromatica Regular — all body text, data values, labels, descriptions
Both fonts loaded via @font-face in index.css. Host files in frontend/public/fonts/.

Wordmark in top bar: 22px, Revista Black, #f0f4f8
Panel section labels: 11px, Aromatica Regular, uppercase, letter-spacing 0.08em, #81C3D7
Data labels: 11px, Aromatica Regular, #94a3b8
Data values: 14px, Aromatica Regular, #f0f4f8
Body text: 13px, Aromatica Regular, #D9DCD6
Muted (citations, trust notes): 11px, Aromatica Regular, #64748b
Query input: 14px, Aromatica Regular, #f0f4f8

---

## Branding — Top Bar

Height: 60px. Background: #0a1628 with noise. Bottom border: 1px #1e3a52.

Left side: logo mark SVG (28x28px, #81C3D7) + wordmark "Veera" (Revista Black, 22px, #f0f4f8). 12px gap between them.

Right side: status pill showing agent state.
Idle: grey pill, "Ready", #64748b background
Thinking: pulsing Steel Blue pill, "Analysing..."
Complete: brief success green flash, returns to idle
Pill text: Aromatica Regular, 11px, uppercase.

---

## Layout

Fixed layout. No page scroll. Everything fits in the viewport.

Top bar: full width, 60px.
Query bar: full width, 80px, background #0f1f38 with noise, bottom border #1e3a52.
Main area: two columns filling remaining viewport height, divided by 1px #1e3a52.
  Left column (62%): Map Panel
  Right column (38%): Insight Panel
Comparison bar: full width below main area, 220px height. Zero height when inactive.

---

## Query Bar

Text input takes most of the width. Submit button on the right.

Input styling: background #0a1628, border #1e3a52, border-radius 8px, padding 12px 16px.
Focus state: border shifts to #3A7CA5 with Steel Blue box-shadow glow at 20% opacity.
Placeholder: "Ask Veera about road safety in the UK or India..."
Disabled during agent processing.

Submit button: background #3A7CA5, hover #2F6690, border-radius 8px, Aromatica Regular 13px, text "Analyse".
Disabled state: background #1e3a52, no hover.

---

## Map Panel

Leaflet fills the full left column. No padding — map bleeds to panel edges.

Tile layer: CartoDB Dark Matter
URL: https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png
Attribution: CartoDB | OpenStreetMap contributors — bottom-right, 10px, #64748b

Default centre: 54.0, -2.0, zoom 6 (UK)
India queries: fly to 20.5, 78.9, zoom 5
Cross-country: UK/India toggle button in map top-right corner

Markers — always circle markers, never default Leaflet icons:
Fatal: radius 9, fill #ef4444, fillOpacity 0.85, weight 1.5, stroke #ffffff
Serious: radius 6, fill #f97316, fillOpacity 0.75, weight 1, stroke #ffffff
Slight: radius 4, fill #eab308, fillOpacity 0.65, weight 0.5, stroke #ffffff

Marker popup: background #0f1f38, border #1e3a52, border-radius 8px. Shows location name, road, total accidents, severity breakdown. Aromatica Regular 12px.

Legend: floating card bottom-left, noise overlay, 130px wide. Shows three severity colours with labels. Aromatica Regular 11px.

---

## Insight Panel

Background #0f1f38, noise. Padding 20px. Scrolls independently.

Each output section = one card.
Card style: background #0a1628, border #1e3a52, border-radius 8px, padding 16px, noise, 8px gap between cards.
Card header: section label, Aromatica Regular, 10px, uppercase, letter-spacing 0.1em, #81C3D7. 1px line #1e3a52 below label.
Card content: Aromatica Regular, 13px, #D9DCD6, line-height 1.6.

Section label mapping:
WHAT HAPPENED → "What Happened"
WHERE IT CLUSTERS → "Where It Clusters"
WHY IT LIKELY HAPPENED → "Why It Happened"
WHAT SHOULD CHANGE → "Recommendations"
INDIA / UK CONTEXT → "India vs UK"
DATA SOURCES → "Sources"
TRUST NOTE → "Trust & Transparency"

TRUST NOTE card: background #0d1a2e, border #16425B, italic text in #64748b.

Loading state: skeleton cards with animated shimmer between #0f1f38 and #162840 on a 1.5s loop.
Content arrival: fade in at 150ms. Do not replace all cards at once.

---

## Comparison Bar

Only renders when INDIA / UK CONTEXT data is present.
Slides up with 200ms ease-out. Collapses with 150ms ease-in.
Background #0f1f38, top border #1e3a52, noise.

Left side (40%): metric selector buttons.
"Per 100K Population" | "Per Billion VKT" | "Per 10K Vehicles"
Active: background #16425B, text #81C3D7
Inactive: background #0a1628, text #64748b

Right side (60%): Recharts BarChart.
Two bars per metric: UK in #3A7CA5, India in #f97316.
No grid lines. Bar labels above bars in Aromatica Regular 11px.
Data source citation beneath chart: Aromatica Regular 10px, #64748b.
Chart background: transparent. No chart border.
Chart title: selected metric name, Aromatica Regular 11px, uppercase, #81C3D7.

---

## Interaction States

All transitions: 150ms ease.
Hover on cards: border shifts from #1e3a52 to #2F6690.
Hover on buttons: background lightens one step.
Focus on inputs: Steel Blue border glow.
No decorative animations. No scroll animations. No entrance animations on data.

---

## What Not to Do

Do not use white backgrounds anywhere.
Do not use colours outside the defined palette without a comment.
Do not add decorative illustrations, hero images, or marketing copy.
Do not show empty panels — hide them or show a muted no-data message.
Do not use Revista Black for body text.
Do not animate data appearing — loading states only.
Do not add navigation or settings UI that reduces the data area.
Do not use default Leaflet pin icons.
Do not apply noise above 0.06 opacity.
