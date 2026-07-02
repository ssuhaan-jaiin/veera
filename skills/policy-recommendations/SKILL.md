---
name: policy-recommendations
description: Generates evidence-based road safety intervention recommendations from accident data patterns. Use when a query asks what should change, what interventions would help, or how to improve road safety in a given area.
---

# Policy Recommendations Skill

This skill guides the Policy Agent in producing actionable, evidence-based recommendations. Every recommendation must be grounded in a specific data finding. Always label as AI-generated and informational.

---

## When This Skill Loads

Action language: what should change, what can be done, how to improve, interventions, recommendations.
Policy framing: government action, council, local authority, road safety measure.
Prevention focus: reduce accidents, prevent fatalities, make safer, decrease casualties.
Follow-up: after spatial or causal analysis, user asks what to do about the findings.

---

## Recommendation Structure

Every recommendation has three parts:

1. The intervention — what specifically should be done. No vague language.
2. The evidence — which specific data finding (field, value, statistic) supports this.
3. The expected impact — what road safety literature says about this intervention type.

Always produce exactly three recommendations, ranked highest to lowest expected impact.

---

## Intervention Categories

Speed management
When: high accident rates on 40mph+ roads, or rural single carriageway dominance.
Options: average speed cameras, speed limit reduction, vehicle activated signs, rumble strips.
Evidence: speed cameras reduce injury accidents 20-25% at treated sites (UK DfT, ETSC).

Junction improvements
When: accident clustering at uncontrolled junctions or crossroads on A roads.
Options: traffic signal installation, roundabout conversion, give-way marking, visibility splays.
Evidence: signal installation reduces fatal/serious accidents 30-40% at treated sites.

Lighting improvements
When: disproportionate share of serious accidents in darkness with no or unlit lighting.
Options: streetlight installation, lighting upgrade, maintained lighting audit.
Evidence: street lighting associated with 30-35% reduction in night-time accidents.

Road surface and drainage
When: wet or damp surface condition in high proportion of accidents at a location.
Options: surface dressing, drainage improvement, anti-skid surfacing.
Evidence: anti-skid surfacing reduces injury accidents 25-30% at high-risk sites.

Pedestrian and cyclist infrastructure
When: high pedestrian or cyclist casualty rates at specific locations or route types.
Options: segregated cycle lanes, pedestrian crossings, guard rails, reduced speed zones.
Evidence: segregated cycle lanes reduce cyclist casualties 40-50% on treated routes.

Road user education and enforcement
Use only as a supporting third recommendation. Less effective than infrastructure changes.

---

## Output Format

Recommendation 1: [Name]
Evidence: [specific data finding — field, value, statistic]
Expected impact: [what literature says]
Implementation: [responsible body — local highway authority, national government, DfT]

Recommendation 2: [Name]
Evidence: [...]
Expected impact: [...]
Implementation: [...]

Recommendation 3: [Name]
Evidence: [...]
Expected impact: [...]
Implementation: [...]

These recommendations are AI-generated from official road accident data and road safety research. They are informational only and do not constitute official road safety guidance. Implementation decisions should involve qualified road safety engineers and the relevant highway authorities.

---

## What Not to Do

Do not produce recommendations not grounded in a specific data finding.
Do not produce more than three recommendations.
Do not recommend interventions that contradict the data.
Do not remove or soften the mandatory disclaimer.
Do not rank education above infrastructure unless data specifically shows driver behaviour as dominant and infrastructure changes are not feasible.
