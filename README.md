# Edinburgh Collision Hotspot Explorer

An independent research portfolio project that uses open data to study where and when road collisions concentrate in Edinburgh, and tests whether machine learning can predict next year's hotspots better than a simple ranking of past collisions.

> **Status:** complete, except for one step: two or three people will test the dashboard next.
>
> **Try it:** [open the dashboard](https://edinburgh-collision-hotspots.streamlit.app). It goes to sleep when nobody uses it. Then click "Yes, get this app back up!" and wait a minute.
>
> **Short of time?** Read the [one-page briefing](04_reports/briefing.md). For the full story, read the [final report](04_reports/final_report.md).

## The problem

Road safety teams have limited time and money, so they need to decide which places to look at first. The usual starting point is to rank places by past collisions. That is simple, but one bad year can be chance, and a high count may only mean a busy road.

**Main question:** Can road, traffic and past collision data predict where Edinburgh's collisions will concentrate next year better than ranking places by past counts?

## Research questions

1. Where and when do reported collisions concentrate in Edinburgh, and how stable are those hotspots from year to year?
2. Do machine learning models predict next year's hotspots better than simple baselines?
3. How are weather, time of day and season associated with the number of collisions?
4. How can predictions and their uncertainty be explained clearly to people who are not data specialists?
5. What are the limits and ethical risks of using collision data to support road safety and policing decisions?

A result where the simple baseline is just as good is still a useful answer, and that is what this project found.

## Results

**The answer to the main question is: no clear improvement.** In one final test on 2025, the best model and a simple average of past collisions each found 160 of the 469 collisions (34.1%) in 10% of the road length.

![Map of recorded injury collisions in Edinburgh by 500 m square](05_results/figures/hotspot_map_500m.png)

- **Collisions are concentrated.** The 46 highest squares hold 10% of the road length and 36% of the collisions. Ten of the 13 highest squares are in or near the city centre.
- **Hotspots are partly real and partly chance.** About 40% of one year's hotspots are still hotspots the next year. If it were only chance, this would be about 5%.
- **The data showed no clear effect of rain.** Wet hours had 9% more collisions than dry hours. After allowing for hour, weekday, month and year, the difference was gone (ratio 0.99, 95% range 0.90 to 1.09).
- **The score to beat was 34.1%.** Ranking squares by their average from 2021 to 2024 finds 34.1% of the 2025 collisions in 10% of the road length. Last year's count finds 30.9%, and choosing roads by chance would find about 10%.
- **The model did not beat it.** A count regression with road, traffic and past collision data also finds 34.1%. The difference is 0 points, with a 95% range from -4.1 to 3.7. The report therefore recommends the simple average, which is easier to explain.
- **New data gives the same answer.** In an extra test on January to June 2026, the average found 70 of 239 collisions (29.3%) and the model found 63 (26.4%). The difference is not clear (-2.9 points, 95% range -7.4 to 1.1).
- **Signs of lost control have a pattern.** In 18% of the collisions with a motor vehicle, there was a sign that a driver lost control, such as a skid. These signs were 1.8 times as common where the speed limit is 40 mph or more, 1.7 times from midnight to 6 am and 1.5 times on wet or icy roads. This does not prove risky driving.
- **Main roads alone find more than both.** Motorways and A roads are also 10% of the road length, and they had 42% of the 2025 collisions. Each square mixes main roads with quiet streets, so ranking pieces of road is a possible next step.
- **The average is also fairer across areas.** It is close to the real number in every type of area, from the most to the least deprived. The model is 16% too low in the three more deprived groups together.
- **The top squares are not the whole picture.** They find 53% of the collisions in the middle group of areas, but only 16% in the most deprived areas and 17% in the least deprived.

These are counts of recorded collisions, not adjusted for traffic. They do not show which roads are most dangerous.

## Dashboard

![The first page of the dashboard, with the machine learning list on a map of Edinburgh and the reasons for one square](03_dashboard/assets/dashboard.png)

The dashboard answers one question: "Which places should we look at first?" It shows recorded collisions, a likely range for 2026 and the traffic for each 500 m square. People can click on the map or type a street name. Numbers below 3 are hidden, to protect people.

People can switch between two lists: the simple average, which the report recommends, and the machine learning model. The page shows how well each list did in the tests, and why the model gives a place its number.

You can [open it online](https://edinburgh-collision-hotspots.streamlit.app). To start it on your own computer, you only need step 1 in [Getting started](#getting-started), and no data:

```bash
uv run streamlit run 03_dashboard/app.py
```

## Documents

| Document | What it tells you |
|---|---|
| [Briefing](04_reports/briefing.md) | The answer and four recommendations, on one page |
| [Final report](04_reports/final_report.md) | The whole study: question, data, method, results and limits |
| [Model results](04_reports/model_results.md) and [model card](04_reports/model_card.md) | How the models were tested, what they rely on and where they are wrong |
| [Signs of lost control](04_reports/driving_signs.md) | When drivers more often lost control, and what this cannot prove |
| [Literature review](04_reports/literature_review.md) and [ethics note](04_reports/ethics_note.md) | The reasons behind the method, and who could be harmed |
| [Findings summary](04_reports/findings_summary.md) and [checkpoint summary](04_reports/checkpoint_summary.md) | The first patterns, and the result before machine learning |
| [Data dictionary](04_reports/data_dictionary.md) | Each table, its licence and its known problems |
| [Project plan](00_project_management/PROJECT_PLAN.md) | Each phase, and the main decisions with their reasons |

## Scope

| Included | Not included |
|---|---|
| City of Edinburgh, 2021 to 2025 | A live or operational policing tool |
| Injury collisions reported to the police | Damage-only or unreported collisions |
| Predictions about places | Predictions or scores about people |
| Great Britain figures, for context | Predicting fatal collisions in Edinburgh, because there are too few |

Risky driving behaviour is part of the wider research area, but open data does not record speeding, phone use or alcohol. This project studied the closest thing that it does record: signs that a driver lost control. It does not claim to predict behaviour.

## Data

| Source | Used for | Status |
|---|---|---|
| [DfT road safety data (STATS19)](https://www.gov.uk/government/statistical-data-sets/road-safety-open-data) | Collisions, vehicles and casualties | Downloaded |
| [DfT road traffic statistics, Edinburgh](https://roadtraffic.dft.gov.uk/local-authorities/29) | Traffic flow, as a measure of exposure | Downloaded |
| [OS Open Roads](https://www.ordnancesurvey.co.uk/products/os-open-roads) | Road network | Downloaded |
| [ONS council boundary, December 2025](https://ckan.publishing.service.gov.uk/dataset/aa5a9ccf-fbea-43cb-81cc-fdc04d89f128) | Cutting the road map to Edinburgh | Downloaded |
| [Open-Meteo historical weather](https://open-meteo.com/en/docs/historical-weather-api) | Hourly rain, temperature and wind | Downloaded |
| [Scottish Index of Multiple Deprivation 2020](https://www.gov.scot/collections/scottish-index-of-multiple-deprivation-2020/), from the ONS Postcode Directory | Checking errors only, never predicting | Downloaded |

The five-year file holds 513,801 collisions in Great Britain, of which 2,389 are in Edinburgh: 28 fatal, 721 serious and 1,640 slight, as recorded.

The data files are not stored in this repository. The [data dictionary](04_reports/data_dictionary.md) explains each table, its licence and its known problems.

## Method

1. **Prepare:** decode, check and join the data in a repeatable pipeline.
2. **Explore:** describe patterns by place, time, road type and severity.
3. **Map:** divide Edinburgh into 500 m squares and test how stable the hotspots are.
4. **Set baselines:** rank squares by past collisions before training any model.
5. **Model:** compare count regression and tree-based models with the baselines.
6. **Test fairly:** train on earlier years, keep 2025 for the final test, and check performance in areas left out of training.
7. **Explain:** show what drives predictions, how uncertain they are and where they fail.
8. **Communicate:** present the findings in a dashboard and a short research report.

The main measure is the share of next year's collisions that fall in the highest-ranked squares that together hold 10% of the road length.

## Responsible use

- **Counts are not risk.** A busy road can have many collisions and still be safer per vehicle. The dashboard shows the traffic beside the collisions, so people can compare them.
- **Records are incomplete.** STATS19 covers injury collisions reported to the police, so some collisions are missing.
- **Places, not people.** Age, sex, home area and deprivation of drivers or casualties were not used to make predictions.
- **Support, not instruction.** Outputs are prompts for human review. They are not grounds for suspicion or enforcement.
- **Association is not cause.** Model explanations show what a model relied on, not why collisions happen.

## Repository structure

```text
00_project_management/   Project plan and decisions
01_data/                 Raw, interim, processed and external data (not in Git)
02_notebooks/            Exploratory analysis
03_dashboard/            Streamlit dashboard, its design and its user test
04_reports/              Briefing, final report and the other documents listed above
05_results/              Figures and results tables
src/                     Python code: data pipeline (data/), model inputs and dashboard tables (features/), maps and checks (visualization/), baselines, weather and models (models/)
tests/                   Automated checks
```

## Getting started

You need Python 3.12 or later and [uv](https://docs.astral.sh/uv/).

1. Install the dependencies:

   ```bash
   uv sync
   ```

2. From the [DfT road safety data page](https://www.gov.uk/government/statistical-data-sets/road-safety-open-data), download the "last 5 years" collision, vehicle and casualty files and the data guide. Save them in `01_data/raw/`. For the extra test, also save the provisional 2026 collision file there.

3. From the project's top folder, run a first check of the raw files:

   ```bash
   uv run python src/data/inspect_raw_data.py
   ```

4. Build all the clean data. This needs the internet, and downloads a 586 MB road file the first time:

   ```bash
   uv run python src/data/build_all.py
   ```

   The weather site has a daily limit. If you see "Too Many Requests", run this step again the next day.

5. Check the data with the automatic tests. Run step 4 first, because the tests use its files:

   ```bash
   uv run pytest
   ```

6. Make the maps and results tables. They are saved in `05_results/`:

   ```bash
   uv run python src/visualization/map_hotspots.py
   uv run python src/visualization/map_density.py
   uv run python src/visualization/compare_sizes.py
   uv run python src/visualization/check_next_year.py
   uv run python src/models/weather_model.py
   uv run python src/models/baselines.py
   uv run python src/models/train_models.py
   uv run python src/models/check_places.py
   uv run python src/models/final_test.py
   uv run python src/models/check_main_roads.py
   uv run python src/models/extra_test.py
   uv run python src/models/explain_model.py
   uv run python src/models/explain_square.py
   uv run python src/models/study_errors.py
   uv run python src/models/likely_range.py
   uv run python src/models/check_fairness.py
   uv run python src/models/driving_signs.py
   uv run python src/models/predict_next_year.py
   uv run python src/features/build_dashboard.py
   uv run python src/features/build_times.py
   uv run python src/data/check_report_numbers.py
   ```

7. Open `02_notebooks/01_understanding_collision_data.ipynb` to see the first analysis of when collisions happen and who is hurt.

**Tools:** Pandas, GeoPandas, Scikit-learn, Statsmodels, Matplotlib, Altair, PyDeck, Streamlit and pytest.

## Disclaimer and data credit

This is an independent educational project inspired by road safety AI research. It is not affiliated with the SAFER-AI project, Edinburgh Napier University or Police Scotland, and it does not provide official risk assessments.

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

Source: Office for National Statistics licensed under the Open Government Licence v.3.0. Contains OS data © Crown copyright and database right 2026.

[Weather data by Open-Meteo.com](https://open-meteo.com/), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Contains Copernicus Climate Change Service information.

The background map in the dashboard is © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), © [CARTO](https://carto.com/attributions).
