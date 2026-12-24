# Project plan: Edinburgh Collision Hotspot Explorer

**Current phase:** Phase 1, reset the foundations
**Last updated:** 24 December 2026

The phases run in order and have no fixed dates. A phase is finished when its "Done when" line is true, not when a certain amount of time has passed.

## 1. Problem and scope

**Main question:** Can road, traffic and past collision data predict where Edinburgh's collisions will concentrate next year better than ranking places by past counts?

**Why Edinburgh**

- It is large enough to show patterns: 2,389 collisions from 2021 to 2025, or about 480 a year.
- A first check found a real signal. Among 464 half-kilometre squares with a collision in 2021 to 2024, the 46 with the most collisions had 34% of the 2025 collisions.
- It is small enough to map, check and explain properly.

That 34% is a first estimate. Phase 5 must reproduce it in a notebook, including squares that have roads but no collisions.

## 2. What changes from the first plan

| Area | Before | Now |
|---|---|---|
| Problem | Undecided | Predict next year's hotspots in Edinburgh |
| Area | All of Great Britain | Edinburgh, with national figures for context |
| Main model | Collision severity | Number of collisions per square next year |
| Severity | Main prediction task | Described in the analysis, not the main model |
| Weather and traffic | Optional | Required, because they answer different questions |
| Literature and ethics | Near the end | A short version first, then updated |
| Baselines | One item among many | Their own phase, before machine learning |
| Progress | Percentages | A clear "Done when" test for each phase |

## 3. Roadmap

| Phase | Focus | Status |
|---|---|---|
| 0 | Environment, raw data and first inspection | Done |
| 1 | Reset the foundations | **Current** |
| 2 | Literature and ethics, first version | To do |
| 3 | Finish the exploratory analysis | Started |
| 4 | Clean and join the data | To do |
| 5 | Hotspot maps, time patterns and baselines | To do |
| | **Checkpoint: first complete version** | |
| 6 | Machine learning | To do |
| 7 | Explanations, uncertainty and fairness | To do |
| 8 | Decision-support dashboard | To do |
| 9 | Final report and presentation | To do |

## 4. Phases

### Phase 1: Reset the foundations

- [x] Agree a draft problem statement and scope
- [x] Rewrite the README and project plan
- [ ] Make the first Git commit. The repository currently has none.
- [ ] Remove the placeholder `main.py`
- [x] Replace the placeholder description in `pyproject.toml`
- [x] Allow small results tables in `05_results/tables/` into Git, and keep private `.rtf` notes out
- [x] Correct `inspect_raw_data.py`: use the right ID columns, and check every row instead of the first 10,000
- [x] Add placeholder files so Git keeps the empty project folders

**Done when:** the first commit exists and someone else could follow the README.

### Phase 2: Literature and ethics, first version

- [ ] Read 8 to 10 sources on hotspot methods, regression to the mean, exposure and place-based policing
- [ ] Record each source's data, method, result, limits and use to this project
- [ ] Write a two-page review that justifies the square size, baselines and measures
- [ ] Write a one-page ethics note covering who could be harmed, how, and what the project will do about it

**Skills:** literature searching, critical reading, responsible AI
**Output:** `04_reports/literature_review.md` and `04_reports/ethics_note.md`
**Done when:** each main method choice has a reason and a source.

### Phase 3: Finish the exploratory analysis

Already done: size and column checks, duplicate check, missing values, yearly counts, severity by speed limit, and collisions by hour.

- [ ] Filter to Edinburgh and compare it with Scotland and Great Britain
- [ ] Analyse month, weekday and hour, including weekday by hour
- [ ] Compare road type, junctions, lighting and road user type
- [ ] Use percentages as well as counts, and state the total behind each percentage
- [ ] Write one sentence under each chart saying what it shows and what it cannot show

**Skills:** Pandas grouping, cross-tabulation, charts, descriptive statistics
**Output:** a clean notebook and a one-page summary of five findings
**Done when:** the notebook runs from top to bottom and the five findings stand on their own.

### Phase 4: Clean and join the data

- [ ] Decode values using the data guide, and treat "unknown" codes as missing
- [ ] Join collisions, vehicles and casualties without double counting
- [ ] Add traffic counts, the road network and hourly weather
- [ ] Move the steps from notebooks into `src/data/`
- [ ] Test unique IDs, row counts after joins, valid dates and locations inside Edinburgh
- [ ] Write a data dictionary with source, licence, meaning and known problems

**Skills:** joins, data quality, reusable code, testing with pytest
**Output:** processed Edinburgh tables, tests and a data dictionary
**Done when:** one command rebuilds the processed data and all tests pass.

### Phase 5: Hotspot maps, time patterns and baselines

- [ ] Build a 500 m grid of every square that contains a road
- [ ] Map collisions and serious collisions, and compare with a density map
- [ ] Repeat with 250 m and 1 km squares to see whether the hotspots move
- [ ] Measure how many hotspots stay hotspots the next year
- [ ] Model daily or hourly collision counts against weather, time and season
- [ ] Score three baselines: last year's count, the average of past years, and an average pulled towards the city mean to reduce the effect of chance

**Skills:** GeoPandas, coordinate systems, spatial joins, density maps, count regression
**Output:** hotspot map, time and weather analysis, and a baseline results table
**Done when:** there is a baseline score that a model must beat.

### Checkpoint: first complete version

Stop here and make the work presentable before starting machine learning.

- [ ] Two-page summary with the question, data, method, one map, baseline result and limits
- [ ] README updated with real results
- [ ] All work committed

**Done when:** a stranger can understand the question, the result and its limits in five minutes.

### Phase 6: Machine learning

- [ ] Predict next year's collisions per square using only information available before that year
- [ ] Start with Poisson or negative binomial regression, then try random forest and gradient boosting
- [ ] Train to predict 2023, tune on 2024, and use 2025 once for the final test
- [ ] Also test on parts of the city left out of training
- [ ] Compare every model with the Phase 5 baselines, with uncertainty ranges
- [ ] If there is too little data, add earlier years from the full DfT file

**Skills:** feature engineering, leakage, validation by time and place, model selection
**Output:** model comparison table and a record of each experiment
**Done when:** the main question has an evidence-based answer, including "no" if that is the result.

### Phase 7: Explanations, uncertainty and fairness

- [ ] Explain the model overall and for single squares, using permutation importance and SHAP
- [ ] Show uncertainty beside each prediction
- [ ] Study the squares the model gets most wrong
- [ ] Check whether errors differ by type of area, using Scottish deprivation data for checking only
- [ ] Write a one-page model card and update the ethics note

**Skills:** explainable AI, error analysis, fairness, plain-English explanation
**Output:** model card and responsible-AI assessment
**Done when:** a non-specialist can say what the model relies on and when not to trust it.

### Phase 8: Decision-support dashboard

- [ ] Define the user and the decision: a road safety analyst choosing which places to review first
- [ ] Build a hotspot map, time patterns, predictions with uncertainty, and a "how to read this" page
- [ ] Label counts, predictions and risk clearly
- [ ] Ask two or three people to complete a short task, then fix what confused them

**Skills:** Streamlit, interactive maps, usability testing
**Output:** working dashboard and short test notes
**Done when:** a first-time user can find a priority location and explain the caution attached to it.

### Phase 9: Final report and presentation

- [ ] Write a report of 8 to 12 pages covering background, method, results, limits and ethics
- [ ] Write a one-page briefing for a steering group
- [ ] Prepare a 10-minute presentation
- [ ] Check that a fresh copy of the repository runs from the README

**Skills:** academic writing, briefing, presenting
**Output:** report, briefing, slides and finished repository
**Done when:** every number in the report can be traced to code.

## 5. How the project covers the research tasks

| Task area | Where it is shown | Evidence today |
|---|---|---|
| Collect and prepare traffic, weather and incident data | Phases 3 and 4 | Collision data downloaded and inspected |
| Find patterns by place and time | Phases 3 and 5 | Yearly and hourly counts only |
| Build and evaluate hotspot models | Phases 5 and 6 | None yet |
| Predict risky driving behaviour | Discussed as a limit | Not covered: open data does not measure it |
| Design and test a dashboard | Phase 8 | None yet |
| Search literature and write reports | Phases 2 and 9 | None yet |
| Use AI ethically and transparently | Phases 2 and 7 | Principles in the README |
| Present to non-technical people | Checkpoint, Phases 8 and 9 | None yet |

## 6. Data notes

- **Edinburgh filter:** use `local_authority_highway_current` equal to `S12000036`. The `local_authority_district` column is blank in this file.
- **Joining tables:** use `collision_index`, which is unique for each collision. `collision_ref_no` repeats, so it is not safe on its own.
- **File order:** the rows are not in random order, so never judge missing values from the first rows. `junction_detail_historic` looks 100% missing in the first 10,000 rows but is 28.7% missing overall.
- **Blank for Scotland:** `lsoa_of_accident_location` and `trunk_road_flag` have no Scottish values. Use Scottish data zones for area comparisons.
- **Missing values:** `-1` means missing, but some columns also use `9` or `99` for unknown. Counting only `-1` understates the gaps.
- **Severity:** changes in how police record injuries affect trends. Use the adjusted severity columns when comparing years or areas.
- **Weather:** the weather column only describes times when a collision happened. To study whether rain matters, the hours without collisions are needed too, which is why hourly weather is added.
- **Weather by place:** weather records are too coarse to separate one Edinburgh street from another. They help explain when collisions happen, not where.
- **Traffic:** many flows are estimated, not counted. Keep the `estimation_method` column and prefer counted values.

## 7. Risks

| Risk | Response |
|---|---|
| Small numbers make hotspots look real by chance | Use several years, show uncertainty, include the pulled-to-average baseline |
| Information from the test year leaks into training | Build features from earlier years only, and test for it |
| 2025 has already been looked at in the first check | Do not tune on 2025, and say so in the report |
| Traffic data covers only some roads | Report coverage and compare results with and without traffic |
| Endless small analyses | Finish the phase output before adding anything new |
| Map is misread as a list of dangerous places | Put counts, traffic and uncertainty side by side |

## 8. Decisions

| Decision | Reason | Status |
|---|---|---|
| Focus on Edinburgh | Enough data, and small enough to do well | Agreed |
| Predict collision counts, not severity | Matches the hotspot question | Agreed |
| Start with 500 m squares | Balance between detail and enough collisions per square | Test in Phase 5 |
| Keep personal characteristics out of predictions | The project is about places, not people | Agreed |

## 9. Starting points for reading

- [Matthews, Newcastle University PhD thesis on the statistical analysis of road safety data](https://dspace.ncl.ac.uk/jspui/bitstream/10443/5506/1/Matthews%20J%20T%202021.pdf). Chapter 5 covers hotspot prediction.
- [Martins de Oliveira and others, 2023, on citywide short-term crash risk prediction](https://link.springer.com/article/10.1007/s44212-023-00032-6). It compares grid squares with other area shapes.
- [Police Scotland Data Ethics Governance Framework, 2022](https://spa.police.uk/publication-library/data-ethics-governance-framework-4-may-2022)
- [UK Government Data and AI Ethics Framework](https://www.gov.uk/government/publications/data-ethics-framework/data-and-ai-ethics-framework)
- [ICO guidance on AI and data protection](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/about-this-guidance/)
