---
name: spatial-analysis
description: Performs geographic hotspot analysis on road accident data. Use when a query asks where accidents happen, which roads or junctions are most dangerous, or requests a map-based view of accident patterns.
---

# Spatial Analysis Skill

This skill guides the Spatial Agent in identifying meaningful geographic patterns in road accident data. The goal is to answer where questions — not just listing locations but identifying clusters that are statistically meaningful and actionable.

---

## When This Skill Loads

Location references: a road name, postcode, city, borough, region, or country.
Spatial language: hotspot, cluster, area, zone, junction, stretch, corridor.
Comparative spatial intent: which roads, where is it worst, most dangerous areas.
Map or visualisation requests: show me on a map, plot accidents, heatmap.

---

## Key STATS19 Fields

accident_index, latitude, longitude, local_authority_district, first_road_class, first_road_number, road_type, junction_detail, junction_control, accident_severity (1=Fatal, 2=Serious, 3=Slight)

MoRTH India: state, road_type, fatalities, injuries (state-level only, no coordinates)

---

## Hotspot Rules

Point-level: 5+ accidents within 100m qualify. For fatal/serious only: 3+ within 200m.
Road-level: accident rate per km exceeds national average for that road class by 50%+.
Area-level: always normalise by road length or VKT before comparing areas. Raw counts are not comparisons.

When data is insufficient for a meaningful hotspot, say so. Do not manufacture clusters.

---

## Output Per Hotspot

- Location name and road identifier
- Coordinate pair (latitude, longitude) if available
- Total accidents in the analysis period
- Breakdown by severity: fatal, serious, slight
- Date range used
- Trend: improving, worsening, or stable if data allows

---

## Coordinate Validation

UK boundary check: latitude 49.5-60.9, longitude -8.2 to 2.0. Exclude records outside these bounds — they are data errors.

India: coordinates not available at incident level. Use state centroids for map visualisation only. Label as approximate state-level data.

---

## What Not to Do

Do not compare raw counts between areas of different sizes without normalisation.
Do not label a single incident as a hotspot.
Do not infer road locations from postcodes — use coordinates from the data.
Do not present locations as dangerous based on fewer than 3 incidents without flagging the limitation.
