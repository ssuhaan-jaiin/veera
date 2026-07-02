---
name: india-uk-comparison
description: Compares road safety metrics between India and the UK using MoRTH and STATS19 data. Use when a query asks about differences between the two countries, or when Indian context adds meaningful value to a UK-focused analysis.
---

# India-UK Comparison Skill

This skill guides the Comparison Agent in producing meaningful, honest comparisons. The two datasets have fundamentally different granularity and methodology. Raw numbers side by side without normalisation are misleading and not permitted.

---

## When This Skill Loads

Explicit comparison: compared to India, UK vs India, how does India compare, both countries.
Indian road safety context: Indian roads, Delhi, MoRTH, national highway India.
AV readiness: are roads ready, infrastructure comparison, road safety before AVs.
Research context: Jaiin 2024 paper, autonomous vehicle trust in India.

---

## Dataset Differences

STATS19 (UK): police-recorded, England/Scotland/Wales, ~100-110k collisions/year, 10m coordinate precision, vehicle and casualty level detail. Under-reporting ~20-40% for slight injuries, much lower for fatalities.

MoRTH (India): compiled from state police reports, all India, ~400-450k accidents/year, state-level only (no incident coordinates), aggregated by cause/road type/state. Under-reporting significantly higher than UK, especially rural roads.

Not directly comparable at incident level. All comparisons must use rates.

---

## Normalisation — Mandatory Reference Values

Deaths per billion VKT (preferred):
UK: ~3.2 (DfT 2022-2023)
India: ~25-30 (MoRTH 2022, NITI Aayog VKT estimates — present as range)

Deaths per 100,000 population:
UK: ~2.4 (DfT 2023)
India: ~11.5 (MoRTH 2022)

Deaths per 10,000 registered vehicles:
UK: ~0.5 (DfT 2023)
India: ~9.2 (MoRTH 2022)

Always state which metric, why you chose it, and cite both sources with years.

---

## What Can Be Compared

Annual fatality counts and rates (most reliable — fatals are least under-reported in both)
Road type breakdown (national highways vs A roads — approximate analogy)
Cause categories (high-level only — methodology differs)
Pedestrian and cyclist casualties (both datasets report separately)
Age distribution of casualties (both include casualty age)

---

## What Cannot Be Compared

Junction-level accident rates, specific road/location frequency, vehicle speed at collision, driver alcohol levels, injury severity distributions. Explain why and offer the nearest available alternative.

---

## Research Context

Jaiin (2024): 86.7% of Indian respondents said roads not suitable for AVs. The UK's record represents what a well-governed road system achieves. India's reflects the challenges respondents were responding to. Comparison shows the gap and what the data says about closing it — not ranking countries.

---

## Output Format

State metric, present both figures, state source and year for each, state normalisation method, note data quality differences.

Example: Road fatalities per 100,000 population: UK 2.4 (DfT 2023), India 11.5 (MoRTH 2022). India's rate is approximately 4.8x higher. Note: UK uses clinician-assessed severity; MoRTH is police-reported and likely under-counts non-highway accidents.

---

## What Not to Do

Do not present raw counts side by side.
Do not describe India as simply more dangerous without metric and reporting caveats.
Do not imply MoRTH has STATS19's precision or coverage.
Do not make policy prescriptions for India's infrastructure.
Do not mix data years without flagging it.
