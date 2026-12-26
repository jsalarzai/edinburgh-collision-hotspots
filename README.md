# SAFER-Research UK: Edinburgh Collision Hotspot Explorer

An independent research portfolio project that uses open data to study where and when road collisions concentrate in Edinburgh, and tests whether machine learning can predict next year's hotspots better than a simple ranking of past collisions.

> **Status:** in progress. The literature review, ethics note and exploratory analysis are finished, with a [one-page summary of five findings](04_reports/findings_summary.md). Cleaning and joining the data is next. There are no model results yet. See the [project plan](00_project_management/PROJECT_PLAN.md) for the current phase.

## The problem

Road safety teams have limited time and money, so they need to decide which places to look at first. The usual starting point is to rank places by past collisions. That is simple, but one bad year can be chance, and a high count may only mean a busy road.

**Main question:** Can road, traffic and past collision data predict where Edinburgh's collisions will concentrate next year better than ranking places by past counts?

## Research questions

1. Where and when do reported collisions concentrate in Edinburgh, and how stable are those hotspots from year to year?
2. Do machine learning models predict next year's hotspots better than simple baselines?
3. How are weather, time of day and season associated with the number of collisions?
4. How can predictions and their uncertainty be explained clearly to people who are not data specialists?
5. What are the limits and ethical risks of using collision data to support road safety and policing decisions?

A result where the simple baseline wins is still a useful answer and will be reported.

## Scope

| Included | Not included |
|---|---|
| City of Edinburgh, 2021 to 2025 | A live or operational policing tool |
| Injury collisions reported to the police | Damage-only or unreported collisions |
| Predictions about places | Predictions or scores about people |
| Great Britain figures, for context | Predicting fatal collisions in Edinburgh, because there are too few |

Risky driving behaviour is part of the wider research area, but the open data does not measure it directly. This project discusses that gap and does not claim to predict behaviour.

## Data

| Source | Used for | Status |
|---|---|---|
| [DfT road safety data (STATS19)](https://www.gov.uk/government/statistical-data-sets/road-safety-open-data) | Collisions, vehicles and casualties | Downloaded |
| [DfT road traffic statistics, Edinburgh](https://roadtraffic.dft.gov.uk/local-authorities/29) | Traffic flow, as a measure of exposure | Planned |
| [OS Open Roads](https://www.ordnancesurvey.co.uk/products/os-open-roads) | Road network and junctions | Planned |
| [Open-Meteo historical weather](https://open-meteo.com/en/docs/historical-weather-api) | Hourly rain, temperature and wind | Planned |

The five-year file holds 513,801 collisions in Great Britain, of which 2,389 are in Edinburgh: 28 fatal, 721 serious and 1,640 slight, as recorded.

Raw data is not stored in this repository.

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

- **Counts are not risk.** A busy road can have many collisions and still be safer per vehicle. Results will say whether traffic has been taken into account.
- **Records are incomplete.** STATS19 covers injury collisions reported to the police, so some collisions are missing.
- **Places, not people.** Age, sex, home area and deprivation of drivers or casualties will not be used to make predictions.
- **Support, not instruction.** Outputs are prompts for human review. They are not grounds for suspicion or enforcement.
- **Association is not cause.** Model explanations show what a model relied on, not why collisions happen.

## Repository structure

```text
00_project_management/   Project plan and decisions
01_data/                 Raw, interim, processed and external data (not in Git)
02_notebooks/            Exploratory analysis
03_dashboard/            Streamlit dashboard (planned)
04_reports/              Literature review, ethics note and final report (planned)
05_results/              Figures, tables and model metrics (planned)
src/                     Reusable Python code
tests/                   Automated checks (planned)
```

## Getting started

You need Python 3.12 or later and [uv](https://docs.astral.sh/uv/).

1. Install the dependencies:

   ```bash
   uv sync
   ```

2. From the [DfT road safety data page](https://www.gov.uk/government/statistical-data-sets/road-safety-open-data), download the "last 5 years" collision, vehicle and casualty files and the data guide. Save them in `01_data/raw/`.

3. From the project's top folder, run a first check of the raw files:

   ```bash
   uv run python src/data/inspect_raw_data.py
   ```

4. Open `02_notebooks/01_understanding_collision_data.ipynb` to see the analysis so far.

**Tools:** Pandas, GeoPandas, Scikit-learn, Statsmodels, Matplotlib, Folium, Plotly and Streamlit.

## Disclaimer and data credit

This is an independent educational project inspired by road safety AI research. It is not affiliated with the SAFER-AI project, Edinburgh Napier University or Police Scotland, and it does not provide official risk assessments.

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
