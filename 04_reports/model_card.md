# Model card: Edinburgh collision hotspots

**Status:** December 2026, after the final test. This is an independent learning project, not a tool in use.

## In short

- **What it does:** ranks 500 m squares in Edinburgh by how many recorded injury collisions they may have next year.
- **What we recommend:** the simple average of past years. Our machine learning model did not beat it.
- **What the model relies on:** mostly where collisions happened before.
- **When not to trust it:** for the exact number in one square, for places with a new road layout, or to say that a place is safe.

## The two methods

| | Past average (recommended) | Model |
|---|---|---|
| How it works | Average collisions per year in the square | Count regression (Poisson) |
| What it uses | Past collisions | Past collisions, road length, main roads, junctions and main road traffic |
| Data | 2021 to 2024 | Learned from 2022 to 2024, using earlier years as clues |
| Collisions found in 2025 | 160 of 469 (34.1%) | 160 of 469 (34.1%) |

"Found" means inside the highest squares that together hold 10% of the road length. Choosing roads by chance would find about 10%. Looking at all motorways and A roads, which are 9.9% of the road length, would find 42.1%, more than both methods. In an extra test on January to June 2026, the average found 29.3% of 239 collisions, the model 26.4% and the main roads 39.7%. The [model results](model_results.md) explain the tests.

## What the model relies on

We mixed up one group of clues at a time and measured how much of the 34.1% was lost.

| Clues mixed up | Points lost |
|---|---|
| All past collision clues | 21.0 |
| All road clues | 3.9 |
| Main road traffic | 0.7 |

For a single square, the prediction is a typical square multiplied by one number for each clue. This gives the same result as SHAP, a common explanation method. It shows what the model used, not why collisions happen.

The [dashboard](../03_dashboard/DESIGN.md) shows these numbers in four groups for each square: past collisions here, past collisions nearby, roads and junctions, and traffic. There, the model learned from 2022 to 2025 and predicts 2026. People can switch between its list and the average, and the average comes first. The model chooses 45 squares and the average chooses 46, and 38 are on both lists.

## How sure we are

Every square has a likely range, made from its past collisions and road length. For example, the highest square averaged 8.5 collisions a year. Its range for 2025 was 3 to 13, and the real number was 3. The range was made to be right 90% of the time. In 2023 to 2025 it was right for 98% of all squares, and for 94% to 96% of the busiest 50.

## Where it is wrong

- **Busiest squares:** the model is too low. In its top eight squares it predicted 4.3 collisions on average, and the real average was 6.5.
- **Quiet squares:** no past collisions does not mean safe. The 512 squares with none in 2021 to 2024 had 31 collisions in 2025.

## Is it worse in poorer areas?

We used the Scottish Index of Multiple Deprivation (2020) to check errors only. It is never used to predict. The table adds up 2023, 2024 and 2025.

| Type of area | Squares | Real collisions | Past average | Model | Found in the top squares |
|---|---|---|---|---|---|
| 1 (most deprived) | 50 | 113 | 122 | 102 | 16% |
| 2 | 64 | 166 | 185 | 140 | 34% |
| 3 | 97 | 339 | 337 | 280 | 53% |
| 4 | 178 | 267 | 283 | 290 | 38% |
| 5 (least deprived) | 274 | 427 | 440 | 467 | 17% |
| No postcodes, such as parks | 312 | 86 | 85 | 199 | 26% |

**This shows** that the past average is close in every group. The model is 16% too low in groups 1 to 3 together, and more than twice too high where there are no postcodes. The top squares miss most collisions in the most deprived areas, and also in the least deprived areas, because many top squares are near the city centre.
**This cannot show** why the groups differ, or anything about the people in the collisions. Group 1 has only 50 squares, so its numbers could change by chance.

## Use it for

Choosing which places a road safety analyst looks at first. A person must check each place and make the decision.

## Do not use it for

- Deciding where police patrol.
- Saying that a place is safe.
- Judging the people who live in an area.
- The only list of places that need help, because about two thirds of collisions happen outside the top squares.
- Any city other than Edinburgh, because it was not tested there.

## Limits of the data

Only injury collisions known to the police are included. The results are not adjusted for traffic, so a high square may be busy and not dangerous. The [ethics note](ethics_note.md) lists the possible harms, and the [data dictionary](data_dictionary.md) lists the sources and credits.
