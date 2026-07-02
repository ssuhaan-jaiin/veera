---
name: causal-reasoning
description: Analyses contributing factors behind road accident patterns. Use when a query asks why accidents happen, what conditions lead to collisions, or requests weather and environmental context for accident data.
---

# Causal Reasoning Skill

This skill guides the Causal Agent in identifying and ranking likely contributing factors. Causal analysis in road safety is probabilistic — it identifies associations, not definitive causes. Every output must reflect this.

---

## When This Skill Loads

Causal language: why, what causes, reason for, contributing factors, what leads to.
Condition references: weather, rain, ice, fog, dark, night, winter, speed, lighting.
Time queries: is it worse in winter, more accidents at night, peak times.
Factor analysis: what makes this road dangerous, risk factors.

---

## Key STATS19 Causal Fields

road_surface_conditions: dry, wet or damp, snow, frost or ice, flood, oil or diesel, mud
weather_conditions: fine, raining, snowing, fog or mist, high winds, unknown (officer-reported, treat as approximation)
light_conditions: daylight, darkness lights lit, darkness lights unlit, darkness no lighting
speed_limit: posted limit only — does not indicate vehicle speed at time of collision
junction_detail and junction_control: junction type and management method
road_type: single carriageway A roads have highest absolute fatal accident count; motorways have lowest rate per VKT

---

## Open-Meteo Enrichment

Use when STATS19 weather field is unknown or more precision is needed.
Requires: accident latitude, longitude, date.
Request hourly data for a 6-hour window centred on accident time.
Variables: temperature_2m, precipitation, wind_speed_10m, visibility, snowfall, weather_code
Base URL: https://archive-api.open-meteo.com/v1/archive
ERA5 is modelled reanalysis data, not direct measurements. Always note this.

---

## Factor Ranking Order

1. Road surface and weather — most directly actionable
2. Light conditions — strong independent risk factor
3. Junction type and control — clear evidence base
4. Speed limit context — distinguish posted vs actual speed
5. Time of day — proxy for fatigue/alcohol/volume, not direct cause

---

## Required Language

Use: associated with (not caused by)
Use: likely contributing factor (not the cause)
Use: the data suggests (not the data proves)
Open-Meteo data: weather records for this location and date indicate
STATS19 weather: as reported by the attending officer
Sample under 20 accidents: note limited statistical confidence explicitly

---

## Output Per Factor

- Factor name
- Field name and value from STATS19
- Frequency or proportion in the accident set
- Comparison to national baseline where available
- Confidence: high (STATS19 field, good coverage) / medium (Open-Meteo) / low (inferred from context)

---

## What Not to Do

Do not present correlation as causation.
Do not call Open-Meteo data recorded weather — it is modelled reanalysis.
Do not omit the confidence level from any factor.
Do not draw conclusions from fewer than 10 accidents without flagging the sample size.
