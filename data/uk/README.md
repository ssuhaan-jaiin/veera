# UK STATS19 Data

Source: UK Department for Transport — Road Safety Data
URL: https://www.data.gov.uk/dataset/cb7ae6f0-4be6-4935-9277-47e5ce24a11f/road-accidents-safety-data
Licence: Open Government Licence v3.0

---

## How to Download

Go to the source URL. Under Resources, download these three files:

Road Safety Data - Collisions - last 5 years (~93 MB)
Road Safety Data - Vehicles - last 5 years (~97 MB)
Road Safety Data - Casualties - last 5 years (~50 MB)

Rename them to:
- collisions_2020_2024.csv
- vehicles_2020_2024.csv
- casualties_2020_2024.csv

Place all three in this directory (data/uk/).
These files are gitignored due to size. Every developer downloads independently.

---

## File Relationships

The three files are relational, linked via accident_index.

collisions: one row per collision — location, date, time, road conditions, weather, severity, junction details.
vehicles: one row per vehicle involved — vehicle type, manoeuvre, speed limit.
casualties: one row per casualty — age, sex, casualty type, severity.

---

## Key Fields Used by Veera

Collisions: accident_index, date, time, longitude, latitude, accident_severity, local_authority_district, first_road_class, first_road_number, road_type, speed_limit, junction_detail, junction_control, road_surface_conditions, weather_conditions, light_conditions

Casualties: accident_index, casualty_class, sex_of_casualty, age_of_casualty, casualty_severity

Vehicles: accident_index, vehicle_type, vehicle_manoeuvre

---

## Data Quality Notes

Accident severity uses clinician-assessed MAIS scale in most forces since 2016. Earlier years may use police-assessed severity.

Coordinates are recorded to ~10m precision in most records. Validate against UK boundary (lat 49.5-60.9, lon -8.2 to 2.0) before use.

Fatal recording is highly reliable. Slight injury recording has ~20-40% estimated under-reporting.
