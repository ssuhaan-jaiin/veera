# India MoRTH Data

Source: Ministry of Road Transport and Highways — Road Accidents in India Report 2022
URL: https://morth.nic.in/road-accident-in-india
Licence: Government of India Open Data Licence

---

## How to Get the Data

MoRTH data is not available as a direct CSV download. Extract from the annual report PDF.

Step 1: Download the 2022 annual report PDF from the URL above.

Step 2: Locate the state-wise accident tables and road type breakdown tables.

Step 3: Create morth_2022_summary.csv with these columns:
state, total_accidents, total_fatalities, total_injuries, nh_accidents, nh_fatalities, sh_accidents, sh_fatalities, other_accidents, other_fatalities

Where nh = national highway, sh = state highway.

Step 4: Create morth_2022_causes.csv with these columns:
cause, accident_count, fatality_count, percentage_of_total

---

## Key National Totals (Pre-Extracted)

Use these for the Comparison Agent when state-level data is not needed:

Total accidents 2022: ~461,312
Total fatalities 2022: ~168,491
Total injuries 2022: ~443,366

Deaths per 100,000 population: ~11.5
Deaths per 10,000 registered vehicles: ~9.2
Deaths per billion VKT: ~25-30 (range — VKT estimate uncertainty)

Top cause of fatal accidents: overspeeding (~66% of fatal accidents)

---

## Data Quality Notes

Under-reporting is significantly higher than STATS19, particularly for rural and unclassified roads.
Fatal accidents are the most reliable figures.
Location data is state-level only — no incident coordinates.
Use state centroids for map visualisation only. Label as approximate state-level data.
