# Model results: can machine learning beat a simple average?

**Status:** December 2026. The final test on 2025 was run once. An extra test on January to June 2026 was also run once.

## Answer

**No clear improvement was found.** On 2025, the final model and the average of past years each found 160 of 469 collisions (34.1%) in 10% of the road length. The average is easier to explain, so it is the method we recommend. But a simpler rule, [looking only at the main roads](#a-simpler-rule-only-the-main-roads), found more collisions than both. An [extra test](#extra-test-january-to-june-2026) on new data gave the same answers. The [model card](model_card.md) explains what the model relies on and where it is wrong.

## What was compared

Each method ranks the 975 squares. The highest squares are chosen until they hold 10% of the road length. The score is the share of that year's collisions inside them.

| Method | What it uses |
|---|---|
| Average (baseline) | Past collisions in the square |
| Count regression (Poisson) | All seven features |
| Random forest | All seven features |
| Gradient boosting | All seven features |

The seven features are road length, main road length, junctions, main road traffic, last year's collisions, the past average, and the past average of nearby squares. The [data dictionary](data_dictionary.md) explains each one.

## Which years were used

The data covers 2021 to 2025. Every prediction needs earlier years to learn from, so there are no scores for 2021 or 2022.

| Year | How it was used |
|---|---|
| 2021 | Only as past data, because there is no earlier year to predict it from |
| 2022 | The first year the models learn from, using past data from 2021 |
| 2023 and 2024 | Checking years, used to compare the models |
| 2025 | Final test |

## Check 1: a new year

Each year was predicted using earlier years only.

| Method | 2023 | 2024 |
|---|---|---|
| **Average (baseline)** | 28.3% | **33.5%** |
| Count regression | 28.3% | 32.4% |
| Random forest | 27.9% | 32.4% |
| Gradient boosting | **28.8%** | 32.4% |

**This shows** that the models are close to the average, but do not clearly beat it.
**This cannot show** exactly how good the models are, because their settings were chosen using these same two years.

## Check 2: hidden parts of the city

The city was cut into 4 km blocks. Each block was predicted by a model that had never seen it.

| Method | 2023 | 2024 |
|---|---|---|
| **Average (baseline)** | **28.3%** | **33.5%** |
| Count regression | 27.2% | 32.4% |
| Random forest | 21.9% | 24.7% |
| Gradient boosting | 23.7% | 25.4% |

**This shows** that the tree models lost much of their score in places they had not seen, and the count regression did not. Without past collisions, no model found more than 21.2%.
**This cannot show** the exact size of the loss, because it depends on where the blocks are drawn.

## Final test: 2025

The count regression was chosen before the 2025 result was opened. It was as good as the other models on new years, better in hidden places, and the easiest to explain.

| Method | Collisions found | Share | 95% range |
|---|---|---|---|
| Last year's count | 145 of 469 | 30.9% | 22.1% to 40.3% |
| **Average of past years** | 160 of 469 | 34.1% | 24.9% to 43.2% |
| **Count regression** | 160 of 469 | 34.1% | 25.3% to 43.0% |
| Model minus average | 0 | 0.0 points | -4.1 to 3.7 points |

We set the rule before the test: if the range of the difference includes 0, the model is not clearly better, and we recommend the average.

**This shows** that road and traffic data added no clear value to past collisions here.
**This cannot show** that machine learning never helps. The range is wide, because there were only 469 collisions. A model could be up to about 4 points better or worse, and this test could not prove it.

## A simpler rule: only the main roads

This check was added after the final test. Motorways and A roads are 9.9% of the road length, so they are a fair comparison with the top squares. The rule uses no collision data to choose the roads. A collision counts when it is closer to a main road than to any other road.

| Rule | 2023 | 2024 | 2025 |
|---|---|---|---|
| Top squares, ranked by the average | 28.3% | 33.5% | 34.1% |
| **All motorways and A roads** | **44.0%** | **42.8%** | **42.1%** |

**This shows** that whole squares are not the best way to use 10% of the road length, because each square mixes main roads with quiet streets. It does not change the comparison between the model and the average, because both used the same squares.
**This cannot show** that a journey on a main road is more dangerous, because main roads carry much more traffic. It also does not say which main road to visit first.

## Extra test: January to June 2026

**Status:** done. The rules were saved in Git before the test was run, in the commit "Write the rules for the extra test before opening 2026".

The Department for Transport published the first six months of 2026 on 26 November 2026. The numbers are provisional, so they can still change. We had not used this data before, so it is a new test for the methods.

**The rules**

1. Use only Edinburgh and only January to June. The file has later months too, but they are not complete.
2. Change nothing in the methods. The average uses 2021 to 2025. The count regression keeps its settings and learns from 2022 to 2025.
3. Use the same score: the share of the collisions in the highest squares that hold 10% of the road length.
4. If the 95% range of "model minus average" includes 0, the model is not clearly better.
5. Also report the share of collisions on main roads, with the same rule as before.
6. Run the test once, and report the result even if we do not like it.

This is a small test, with 239 collisions, so the ranges are wide. It does not replace the final test on 2025.

**The result**

| Method | Collisions found | Share | 95% range |
|---|---|---|---|
| Last year's count | 61 of 239 | 25.5% | 17.7% to 33.6% |
| **Average of past years** | 70 of 239 | 29.3% | 21.0% to 37.7% |
| Count regression | 63 of 239 | 26.4% | 18.1% to 34.4% |
| Model minus average | -7 | -2.9 points | -7.4 to 1.1 points |
| All motorways and A roads | 95 of 239 | 39.7% | |

**This shows** the same answers on data that we had never used. The range of the difference includes 0, so the model is not clearly better than the average. Main roads alone found more than both again.
**This cannot show** that the average works worse now than in 2025. Its share is lower (29.3% against 34.1%), but the range is wide and includes 34.1%. The numbers are also provisional, and they cover only half a year.

## Record of the settings tried

All settings were tried on 2023 and 2024 only. These trial scores were not saved as a table in the repository.

| Model | Settings tried | Score range, 2023 | Score range, 2024 | Kept |
|---|---|---|---|---|
| Count regression | 3 values of `alpha` (0.01, 0.1, 1) | 26.1% to 28.3% | 30.4% to 32.4% | `alpha=1` |
| Random forest | 12 combinations of leaf size, features per split and loss | 23.9% to 28.5% | 28.2% to 32.5% | 300 trees, leaf size 5 |
| Gradient boosting | 12 combinations of learning rate, number of trees and tree size | 25.4% to 28.8% | 29.7% to 33.3% | 200 trees, 4 leaves |

## Limits

- **2025 was not completely new.** The simple average had already been scored on 2025 before the models were built. The models' own 2025 results were not looked at until the final test. The extra test on 2026 used completely new data and gave the same answer.
- **Counts are not risk.** The score rewards finding places with many collisions, not places where each journey is dangerous.
- **Squares mix main roads and quiet streets.** Ranking pieces of road, and not squares, is a possible next step.
- **Traffic covers main roads only.** People walking are not counted at all.
- **The road map is from October 2026,** so it is slightly newer than the collisions.
- **There are only five years of data.** Adding earlier years is a possible next step.
