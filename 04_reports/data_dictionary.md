# Data dictionary

This file explains the data tables used in this project. One command builds them all:

```bash
uv run python src/data/build_all.py
```

The tables are saved in `01_data/processed/`, except the deprivation table, which is in `01_data/external/`. They are not stored in Git. In this file, "crash" means the same as "collision" in the other documents.

## Sources and licences

| Data | Source | Licence |
|---|---|---|
| Crashes, vehicles and casualties | [DfT road safety data (STATS19)](https://www.gov.uk/government/statistical-data-sets/road-safety-open-data) | Open Government Licence v3.0 |
| Traffic counts | [DfT road traffic statistics](https://roadtraffic.dft.gov.uk/local-authorities/29) | Open Government Licence v3.0 |
| Hourly weather | [Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api), using the ERA5 weather model | CC BY 4.0 |
| Council boundary | [ONS local authority districts, December 2025](https://ckan.publishing.service.gov.uk/dataset/aa5a9ccf-fbea-43cb-81cc-fdc04d89f128) | Open Government Licence v3.0 |
| Roads | [OS Open Roads](https://www.ordnancesurvey.co.uk/products/os-open-roads), October 2026 | Open Government Licence v3.0 |
| Deprivation ranks | [Scottish Index of Multiple Deprivation 2020](https://www.gov.scot/collections/scottish-index-of-multiple-deprivation-2020/) (Scottish Government), from the ONS Postcode Directory, August 2026 | [Open Government Licence v3.0](https://www.ons.gov.uk/methodology/geography/licences) |

**Credits**

- Contains public sector information licensed under the Open Government Licence v3.0.
- Source: Office for National Statistics licensed under the Open Government Licence v.3.0.
- Contains OS data © Crown copyright and database right 2026.
- Contains Royal Mail data © Royal Mail copyright and database right 2026.
- [Weather data by Open-Meteo.com](https://open-meteo.com/). Contains Copernicus Climate Change Service information.

## 1. Crashes: `edinburgh_crashes.csv`

One row is one crash. 2,389 rows and 28 columns, from January 2021 to December 2025.

| Column | Meaning | Missing |
|---|---|---|
| `collision_index` | ID of the crash. Different for every row | 0 |
| `date_time` | Date and time of the crash, in UK clock time | 0 |
| `location_easting_osgr`, `location_northing_osgr` | Position in metres (British National Grid) | 0 |
| `longitude`, `latitude` | Position in degrees | 0 |
| `collision_severity` | The most serious injury in the crash: Fatal, Serious or Slight | 0 |
| `road_type` | Type of road, such as Single carriageway or Roundabout | 17 |
| `speed_limit` | Speed limit in miles per hour | 0 |
| `junction_detail` | Type of junction | 45 |
| `light_conditions` | Daylight, or dark with or without street lights | 0 |
| `weather_conditions` | Weather recorded by the police | 60 |
| `road_surface_conditions` | Road surface, such as Dry or Wet or damp | 1 |
| `number_of_vehicles` | All vehicles in the crash, including bicycles | 0 |
| `number_of_casualties` | People hurt or killed in the crash | 0 |
| `hurt_...` (7 columns) | People hurt or killed, by type, such as `hurt_pedestrian` | 0 |
| `vehicles_...` (6 columns) | Vehicles in the crash, by type, such as `vehicles_bicycle` | 0 |

## 2. Hours: `edinburgh_hours.csv`

One row is one hour, including hours with no crash. 43,823 rows and 7 columns. Nothing is missing.

| Column | Meaning |
|---|---|
| `hour_gmt` | Start of the hour, in GMT |
| `temperature_2m` | Air temperature at the end of the hour, in °C |
| `precipitation` | Rain and snow that fell during the hour, in mm |
| `snowfall` | Snow that fell during the hour, in cm |
| `wind_speed_10m` | Wind speed at the end of the hour, in km/h |
| `wind_gusts_10m` | Wind gust speed at the end of the hour, in km/h |
| `crashes` | Number of crashes in the hour |

## 3. Traffic: `edinburgh_traffic.csv`

One row is one place on a road in one year. 493 rows and 10 columns, from 106 places.

| Column | Meaning | Missing |
|---|---|---|
| `count_point_id` | ID of the place | 0 |
| `year` | 2021 to 2025 | 0 |
| `road_name` | Road number, such as A1. Minor roads have only the letter C or U | 0 |
| `road_type` | Major or Minor | 0 |
| `easting`, `northing` | Position in metres (British National Grid) | 0 |
| `link_length_km` | Length of road that the figure covers. Not given for minor roads | 50 |
| `estimation_method` | Counted in that year, or Estimated | 0 |
| `pedal_cycles` | Average bicycles per day | 0 |
| `all_motor_vehicles` | Average motor vehicles per day | 0 |

## 4. Roads: `edinburgh_roads.gpkg`

One row is one piece of road, cut at the council boundary. 19,622 pieces, about 2,000 km in total.

| Column | Meaning | Missing |
|---|---|---|
| `road_id` | ID of the road piece. Different for every row | 0 |
| `road_name` | Street name | 3,595 |
| `road_number` | Road number, such as A1. Most streets do not have one | 17,615 |
| `road_function` | Role of the road, such as A Road or Local Road | 0 |
| `road_form` | Shape of the road, such as Single Carriageway or Roundabout | 0 |
| `length_m` | Length in metres | 0 |
| `geometry` | The line on the map (British National Grid) | 0 |

## 5. Grid: `edinburgh_grid_500m.gpkg`

One row is one 500 m square that contains a road. 975 rows and 3 columns. Nothing is missing.

| Column | Meaning |
|---|---|
| `square_id` | ID of the square: the easting and northing of its bottom left corner, such as `325500_673500` |
| `road_m` | Length of road in the square, in metres |
| `geometry` | The square on the map (British National Grid) |

## 6. Squares: `edinburgh_squares_500m.gpkg`

The same 975 squares, with crash counts added. 10 columns. Nothing is missing. 485 squares have no crash.

| Column | Meaning |
|---|---|
| `square_id`, `road_m`, `geometry` | The same as in the grid |
| `crashes_2021` to `crashes_2025` (5 columns) | Crashes in the square in each year |
| `crashes` | Crashes in all five years |
| `fatal_or_serious` | Fatal or serious crashes in all five years |

## 7. Features: `edinburgh_features.csv`

The table that the models use. One row is one square in one target year. 3,900 rows (975 squares and 4 target years, 2022 to 2025) and 10 columns. Nothing is missing. Everything about crashes and traffic comes from years before the target year.

| Column | Meaning |
|---|---|
| `square_id` | ID of the square |
| `target_year` | The year to predict |
| `road_m` | Length of road, in metres |
| `main_road_m` | Length of motorways and A roads, in metres |
| `junctions` | Places where three or more pieces of road meet |
| `main_traffic` | Traffic on motorways and A roads in the year before, in thousands of vehicle kilometres per day. Each piece of road takes the figure from the nearest count place on the same road. 0 means that there is no main road |
| `last_year` | Crashes in the year before |
| `past_average` | Average crashes per year in all the years before, from 2021 |
| `nearby_average` | Average of `past_average` in the squares that touch this one |
| `crashes` | Crashes in the target year. This is what the models try to predict |

## 8. Deprivation: `edinburgh_deprivation.csv`

One row is one postcode in use in Edinburgh. 13,678 rows and 5 columns. Nothing is missing. This table is used **only to check errors**. It is never used to predict.

| Column | Meaning |
|---|---|
| `postcode` | The postcode |
| `easting`, `northing` | Position in metres (British National Grid) |
| `data_zone` | Code of the small area that the postcode is in. Edinburgh has 597 |
| `deprivation_rank` | Rank of the small area in Scotland. 1 is the most deprived and 6,976 is the least deprived |

Each square takes the middle rank (median) of its postcodes. 312 of the 975 squares have no postcode.

## 9. One more raw file: January to June 2026

The extra test reads one more raw file, `dft-road-casualty-statistics-collision-provisional-2026.csv`, published on 26 November 2026. It has 239 crashes in Edinburgh from January to June 2026. The numbers are provisional. The file also has later months, but they are not complete, so we do not use them. This data is not in the tables above, and it is **never used to train a model**.

## Known problems

**1. Crash records:** The data has only injury crashes that the police know about. Some crashes are never reported, so the real number is higher.

**2. Roundabouts:** In `junction_detail`, most roundabouts are mixed with places that are not junctions. To count crashes at roundabouts, use `road_type`.

**3. Weather:** The weather data gives one figure for the whole city each hour. It can show when it was wet, but not which streets were wet. It is also an estimate: when the police recorded rain, it agreed 71% of the time (184 of 260 crashes).

**4. Traffic:** Most small streets have no traffic count. If a street has many crashes, we cannot say if it is dangerous or just busy.

**5. Locations:** Five crashes are just outside the city boundary. Our road map is cut at the boundary, so the roads for these crashes are missing. Four of them are on the roads to and over the Forth bridges. Three of the five are in squares with no road in our map, so the squares have 2,386 crashes and not 2,389. Five other crashes are inside the city but 57 to 116 metres from a road, and we do not know why.

**6. Road map date:** The road map is from October 2026, so it is a little newer than the crashes. A road built or changed after a crash could be wrong for that year.

**7. Deprivation:** The rank describes a small area, not each person in it. It also does not describe the people in a crash, who may live somewhere else. The ranks are from 2020. The Scottish Government plans to publish [new ranks on 28 January 2027](https://blogs.gov.scot/statistics/2026/11/26/update-on-the-scottish-index-of-multiple-deprivation/).
