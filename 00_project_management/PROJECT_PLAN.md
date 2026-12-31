# Project plan: Edinburgh Collision Hotspot Explorer

**Current phase:** Phase 9, final report and presentation. The user test is next
**Last updated:** 30 December 2026

The phases run in order and have no fixed dates. A phase is finished when its "Done when" line is true, not when a certain amount of time has passed.

## 1. Problem and scope

**Main question:** Can road, traffic and past collision data predict where Edinburgh's collisions will concentrate next year better than ranking places by past counts?

**Why Edinburgh**

- It is large enough to show patterns: 2,389 collisions from 2021 to 2025, or about 480 a year.
- A first check found a real signal. Among 464 half-kilometre squares with a collision in 2021 to 2024, the 46 with the most collisions had 34% of the 2025 collisions.
- It is small enough to map, check and explain properly.

Phase 5 repeated this check with all 975 squares that contain a road, and also got 34% (34.1%, in 47 squares that hold 10% of the road length).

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
| 1 | Reset the foundations | Done |
| 2 | Literature and ethics, first version | Done |
| 3 | Finish the exploratory analysis | Done |
| 4 | Clean and join the data | Done |
| 5 | Hotspot maps, time patterns and baselines | Done |
| | **Checkpoint: first complete version** | Done |
| 6 | Machine learning | Done |
| 7 | Explanations, uncertainty and fairness | Done |
| 8 | Decision-support dashboard | Built. Only the test with people is left |
| 9 | Final report and presentation | **Current.** Written, and the user test will be added |
| 10 | Signs of lost control, and machine learning in the dashboard | Done |

## 4. Phases

### Phase 1: Reset the foundations

- [x] Agree a draft problem statement and scope
- [x] Rewrite the README and project plan
- [x] Make the first Git commit
- [x] Remove the placeholder `main.py`
- [x] Replace the placeholder description in `pyproject.toml`
- [x] Allow small results tables in `05_results/tables/` into Git, and keep private `.rtf` notes out
- [x] Correct `inspect_raw_data.py`: use the right ID columns, and check every row instead of the first 10,000
- [x] Add placeholder files so Git keeps the empty project folders

**Done when:** the first commit exists and someone else could follow the README.

### Phase 2: Literature and ethics, first version

- [x] Choose and check ten sources, and set up the notes and outlines
- [x] Read the ten sources, starting with the first five
- [x] Record each source's data, method, result, limits and use to this project
- [x] Write a two-page review that justifies the square size, baselines and measures
- [x] Write a one-page ethics note covering who could be harmed, how, and what the project will do about it

**Skills:** literature searching, critical reading, responsible AI
**Output:** `04_reports/literature_review.md` and `04_reports/ethics_note.md`
**Done when:** each main method choice has a reason and a source.

### Phase 3: Finish the exploratory analysis

Already done: size and column checks, duplicate check, missing values, yearly counts, severity by speed limit, and collisions by hour.

- [x] Filter to Edinburgh and compare it with Scotland and Great Britain
- [x] Analyse month, weekday and hour, including weekday by hour
- [x] Compare road type, junctions, lighting and road user type
- [x] Use percentages as well as counts, and state the total behind each percentage
- [x] Write one sentence under each chart saying what it shows and what it cannot show

**Skills:** Pandas grouping, cross-tabulation, charts, descriptive statistics
**Output:** a clean notebook and a one-page summary of five findings
**Done when:** the notebook runs from top to bottom and the five findings stand on their own.

### Phase 4: Clean and join the data

- [x] Decode values using the data guide, and treat "unknown" codes as missing
- [x] Join collisions, vehicles and casualties without double counting
- [x] Add traffic counts, the road network and hourly weather
- [x] Move the steps from notebooks into `src/data/`
- [x] Test unique IDs, row counts after joins, valid dates and locations inside Edinburgh
- [x] Write a data dictionary with source, licence, meaning and known problems

**Skills:** joins, data quality, reusable code, testing with pytest
**Output:** processed Edinburgh tables, tests and a data dictionary
**Done when:** one command rebuilds the processed data and all tests pass.

### Phase 5: Hotspot maps, time patterns and baselines

- [x] Build a 500 m grid of every square that contains a road
- [x] Map collisions and serious collisions, and compare with a density map
- [x] Repeat with 250 m and 1 km squares to see whether the hotspots move
- [x] Measure how many hotspots stay hotspots the next year
- [x] Model hourly collision counts against rain, time and season
- [x] Score three baselines: last year's count, the average of past years, and an average pulled towards what is expected for the road length, to reduce the effect of chance

**Skills:** GeoPandas, coordinate systems, spatial joins, density maps, count regression
**Output:** hotspot map, time and weather analysis, and a baseline results table
**Done when:** there is a baseline score that a model must beat.
**Result:** the average of past years finds 34.1% of the 2025 collisions in 10% of the road length. This is the score to beat.

### Checkpoint: first complete version

Stop here and make the work presentable before starting machine learning.

- [x] Two-page summary with the question, data, method, one map, baseline result and limits
- [x] README updated with real results
- [x] All work committed

**Done when:** a stranger can understand the question, the result and its limits in five minutes.

### Phase 6: Machine learning

- [x] Predict next year's collisions per square using only information available before that year
- [x] Start with Poisson or negative binomial regression, then try random forest and gradient boosting
- [x] Tune on 2023 and 2024, each predicted from earlier years only, and use 2025 once for the final test
- [x] Also test on parts of the city left out of training
- [x] Compare every model with the Phase 5 baselines, with an uncertainty range for the final test
- [x] Added after the final test: compare the top squares with a very simple rule, only the main roads
- [x] Added after the final test: one extra test on January to June 2026, with the rules saved first
- [ ] Optional, left for later: add earlier years from the full DfT file, because the final range is wide

**Skills:** feature engineering, leakage, validation by time and place, model selection
**Output:** model comparison table and a record of each experiment
**Done when:** the main question has an evidence-based answer, including "no" if that is the result.
**Result:** no clear improvement. On 2025, the count regression and the average of past years each found 160 of 469 collisions (34.1%). Main roads alone, with the same length of road, had 42.1%. See [model results](../04_reports/model_results.md).

### Phase 7: Explanations, uncertainty and fairness

- [x] Explain the model overall and for single squares, using permutation importance and the model's own multipliers, which give the same result as SHAP
- [x] Give each prediction a likely range, and check how often the range is right
- [x] Study the squares the model gets most wrong
- [x] Check whether errors differ by type of area, using Scottish deprivation data for checking only
- [x] Write a short model card and update the ethics note

**Skills:** explainable AI, error analysis, fairness, plain-English explanation
**Output:** model card and responsible-AI assessment
**Done when:** a non-specialist can say what the model relies on and when not to trust it.
**Result:** the model relies mostly on past collisions. The past average is close in every type of area, but the model is too low in the more deprived areas. See the [model card](../04_reports/model_card.md).

### Phase 8: Decision-support dashboard

- [x] Define the user and the decision: a road safety analyst choosing which places to review first
- [x] Build a hotspot map, time patterns, predictions with uncertainty, and a "how to read this" page
- [x] Label counts, predictions and risk clearly
- [x] Check the design in the window sizes of a phone, a tablet and a laptop, and fix five problems before the test with people
- [ ] Ask two or three people to complete a short task, then fix what confused them

**Skills:** Streamlit, interactive maps, usability testing
**Output:** working dashboard and short test notes
**Done when:** a first-time user can find a priority location and explain the caution attached to it.

### Phase 9: Final report and presentation

- [x] Write a complete draft of the report
- [x] Trace every number in the report's tables to a script
- [x] Write a one-page [briefing](../04_reports/briefing.md) for a steering group
- [x] Prepare a 10-minute presentation with speaker notes
- [x] Check that a fresh copy of the repository runs from the README
- [ ] Read the whole report and correct it
- [ ] Add the user test to the report

**Skills:** academic writing, briefing, presenting
**Output:** report, briefing, slides and finished repository
**Done when:** every number in the report can be traced to code.

### Phase 10: Two additions

We added this phase after a review of the research tasks. Two of them were not fully covered: patterns of risky driving, and AI in the dashboard.

- [x] Write the rules for "signs of lost control", and say that we had already looked at the data once
- [x] Find when these signs are more common, with a test and a results table
- [x] Let the final model choose places for 2026, and save its reasons
- [x] Let people switch between the two lists in the dashboard
- [x] Take a new picture of the dashboard, and update the slides

**Skills:** defining a measure, count regression, explainable AI in a dashboard
**Output:** `04_reports/driving_signs.md` and a second list in the dashboard
**Done when:** a user can compare the two lists and see why the model chose a place.
**Result:** signs of lost control were more common on faster roads, on wet or icy roads and late at night. The two lists share 38 places.

## 5. How the project covers the research tasks

| Task area | Where it is shown | Evidence today |
|---|---|---|
| Collect and prepare traffic, weather and incident data | Phases 3 and 4 | Collision, weather, traffic and road data cleaned and joined, with automatic tests and a data dictionary |
| Find patterns by place and time | Phases 3 and 5 | Patterns by month, weekday, hour, road type and road user, with five findings. Hotspot maps, a density map, a check of three square sizes, and a model of rain and time |
| Build and evaluate hotspot models | Phases 5 and 6 | Three baselines and three models compared, tested on new years and hidden places, with one final test on 2025 |
| Find patterns linked to risky driving | Phase 10 | Partly covered: signs of lost control by speed limit, time, road surface and junction. Open data does not record speeding, phone use or alcohol |
| Design and test a dashboard | Phases 8 and 10 | Working dashboard with three pages, two lists to compare, a search box, the model's reasons for each place, an accessibility check and automatic tests. The test with people is next |
| Search literature and write reports | Phases 2 and 9 | Literature review of ten sources, and a complete draft of the final report |
| Use AI ethically and transparently | Phases 2 and 7 | Ethics note, model card, and a check of errors in more and less deprived areas |
| Present to non-technical people | Checkpoint, Phases 8 and 9 | One-page briefing, 11 slides with speaker notes, one-page findings summary and two-page checkpoint summary |

## 6. Data notes

- **Edinburgh filter:** use `local_authority_highway_current` equal to `S12000036`. The `local_authority_district` column is blank in this file.
- **Joining tables:** use `collision_index`, which is unique for each collision. `collision_ref_no` repeats, so it is not safe on its own.
- **File order:** the rows are not in random order, so never judge missing values from the first rows. `junction_detail_historic` looks 100% missing in the first 10,000 rows but is 28.7% missing overall.
- **Blank for Scotland:** `lsoa_of_accident_location` and `trunk_road_flag` have no Scottish values. Use Scottish data zones for area comparisons.
- **Missing values:** `-1` means missing, but some columns also use `9` or `99` for unknown. Counting only `-1` understates the gaps.
- **Severity:** changes in how police record injuries affect national trends. All Edinburgh collisions from 2021 to 2025 use the injury-based system, so they can be compared with each other. Use the adjusted columns for Great Britain, and check again if earlier years are added.
- **Weather:** the weather column only describes times when a collision happened. To study whether rain matters, the hours without collisions are needed too, which is why hourly weather is added.
- **Weather by place:** weather records are too coarse to separate one Edinburgh street from another. They help explain when collisions happen, not where.
- **Traffic:** many flows are estimated, not counted. Keep the `estimation_method` column and prefer counted values.
- **Road map edge:** roads are cut at the council boundary, so five collisions just outside it, four of them on the roads to and over the Forth bridges, are far from any road in our map. Two of them are still inside a square that contains a road, so they are counted. The other three are left out, so the squares hold 2,386 of the 2,389 collisions.

## 7. Risks

| Risk | Response |
|---|---|
| Small numbers make hotspots look real by chance | Use several years, show uncertainty, include the pulled-to-average baseline |
| Information from the test year leaks into training | Build features from earlier years only, and test for it |
| 2025 has already been looked at in the first check | Do not tune on 2025, and say so in the report. An extra test on January to June 2026 used completely new data |
| Traffic data covers only some roads | Report coverage and compare results with and without traffic |
| Endless small analyses | Finish the phase output before adding anything new |
| Map is misread as a list of dangerous places | Put counts, traffic and uncertainty side by side |

## 8. Decisions

| Decision | Reason | Status |
|---|---|---|
| Focus on Edinburgh | Enough data, and small enough to do well | Agreed |
| Predict collision counts, not severity | Matches the hotspot question | Agreed |
| Use 500 m squares | With 250 m squares, the result fell from 48% to 36% on a new year. With 500 m it fell only from 36% to 34% | Kept after testing |
| Leave out three collisions near the Forth bridges | They are outside the boundary and in squares with no road in our map | Can be changed |
| Keep restricted local access roads in the road length | They are 17% of the road length. Without them, the average finds 31% of the 2025 collisions instead of 34%, and it still beats last year's count | Can be changed |
| Pull the average towards the level expected for the road length, not one city mean | Pulling every square towards the same number does not change their order | Can be changed |
| Main measure: share of 2025 collisions in the highest-ranked squares that together hold 10% of road length | The top 10% of squares can cover different amounts of road | Agreed after the reading |
| Use the count regression as the final model | As good as the tree models on new years, better in hidden places, and the easiest to explain. Chosen before opening 2025 | Agreed |
| Report that main roads alone find more than the top squares | Motorways and A roads are 9.9% of the road length and had 42.1% of the 2025 collisions. We found this after the final test. Leaving it out would be selective reporting | Agreed |
| Use January to June 2026 only for one extra test, not for training or new findings | It is half a year and provisional, and it was the only data that we had not used for any choice | Agreed |
| Explain the model with its own multipliers, not the SHAP package | For this type of model the result is the same, checked once with SHAP, and it needs no extra package | Agreed |
| Show the model's list in the dashboard, but second | People can compare it with the average and see its reasons. The average stays first, because the model did not beat it | Agreed |
| Move only the border of the chosen place, never the map | The motion shows people where the place is. If the whole map moved, they could lose their place | Agreed |
| Study signs of lost control, not risky driving | Open data records skidding and leaving the road, but not speeding, phone use or alcohol | Agreed |
| Use deprivation data only to check errors | The project is about places, not people, and a rank describes an area and not a person | Agreed |
| Show "fewer than 3" for very small numbers in the dashboard and on the maps | A single crash on a small street could point to one person | Agreed |
| Keep personal characteristics out of predictions | The project is about places, not people | Agreed |

## 9. Reading

The ten sources for Phase 2, with questions and notes, are in [`04_reports/reading_notes.md`](../04_reports/reading_notes.md).
