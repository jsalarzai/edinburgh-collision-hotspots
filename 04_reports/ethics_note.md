# Ethics note: collision hotspot prediction

**Status:** second version, December 2026. Updated after the prediction model was built and tested.

This is a learning project, not a formal assessment. The headings follow Police Scotland's draft framework [1].

## 1. Purpose and intended use

This tool predicts where recorded collisions may be highest in Edinburgh. Road safety staff could use it to choose places for a closer look, such as a site visit. A person must always make the decision. It must never decide where police patrol. This limit matters because Police Scotland's 2025–2027 strategy lists "predictive analytics for resource deployment" as a possible use of AI [2].

We scored the tool on the framework's 11 triage questions. For road safety use, only data quality scored High. For patrols, novelty and public concern would also score High. The full table is in the [reading notes](reading_notes.md).

## 2. Value and impact

Road users could benefit if dangerous places are checked earlier. We compared our model with a simple average of past collisions. The model was not clearly better, so we recommend the simple average.

## 3. Effectiveness and accuracy

Collision numbers change by chance, so some predictions will be wrong. In the final test on 2025, the highest squares, with 10% of the road length, held 34.1% of the collisions, so about two thirds happened elsewhere. A place wrongly included could waste money. A place wrongly missed could stay dangerous. For example, 512 squares had no collision from 2021 to 2024, and 31 collisions happened in them in 2025. The [model card](model_card.md) reports the errors.

## 4. Necessity and proportionality

We need only location, date, time, severity and type of road user, plus road, traffic and weather data. We will leave out details such as age and sex, because the predictions do not need them. To study [signs of lost control](driving_signs.md), we also used how each vehicle moved, such as skidding or leaving the road, but never who was driving. Age was used only once, to describe child casualties in the [findings summary](findings_summary.md). We used area deprivation only to check whether errors are worse in some areas. The past average was close in every type of area. The model was too low in the more deprived areas (16% too low in groups 1 to 3 of 5 together), which is another reason to prefer the average.

## 5. Transparency and explainability

Beside every prediction, users must see the likely range, the years of data used, the traffic level where it is known, and this warning: "Recorded crashes only. Some are missing." The [dashboard](../03_dashboard/DESIGN.md) does this. If they choose the machine learning list, they also see its test result and the reasons for each place.

## 6. Reliability and security

We use public data with no names. It is stored in the project's `01_data` folder on one computer and is not uploaded to GitHub. Even so, a small square with one serious collision could point to a real person. About 41% of Edinburgh's collision squares had only one or two collisions in five years. Any shared map will therefore show totals for several years, never single collisions. Very small counts will appear as "fewer than 3" and not as blank, so that the place does not look safe.

## 7. Possible harms

| Possible harm | Who is affected | How it could happen | What this project will do |
|---|---|---|---|
| Places with under-reported collisions look safe | Cyclists especially | In England, cyclists' hospital records link to police records least often (23%) [3] | Warn that "no records" does not mean "safe" |
| Busy roads are labelled dangerous only because they are busy | Residents and planners | Counts ignore traffic | Show traffic beside the count, and say where it is unknown |
| More patrols lead to more records, which lead to more patrols | Communities patrolled more | Officers record what they see where they are sent. Simulations based on US crime data show this loop [4] | State that it is not for patrols, and compare serious collisions with all collisions |
| A map gives a neighbourhood a bad name | Residents and businesses | "Hotspot" sounds like "bad area" | Name roads, not neighbourhoods |
| Help goes mostly to the city centre | People in other areas, including the most deprived | The top squares found 53% of collisions in the middle group of areas, but only 16% in the most deprived areas and 17% in the least deprived | Report this result, and say that the top squares must not be the only list |
| Users trust a prediction more than they should | All road users | One exact number looks certain | Show a range and past errors |
| Drivers are blamed for a collision | Drivers | "Lost control" can sound like a fault | Say that ice, a fault in the vehicle or another driver can be the cause, and never study single drivers |
| Old data hides a recent change | People using a redesigned road | The model learns from the old layout | Ask users to check for recent changes |

## 8. When not to use this

- Do not use this to decide where officers patrol.
- Do not use this to say that a place is safe.
- Do not use this to judge the people who live in an area.
- Do not use the top squares as the only list of places that need help.

## References

1. Police Scotland (2022). [Data Ethics Governance Framework, version 1.2, draft](https://www.spa.police.uk/spa-media/gy1f5bnj/rep-c-20220422-item-5-2-data-ethics-governance-framework.pdf).
2. Police Scotland. [Digital, Data and Technology Strategy 2025–2027](https://www.scotland.police.uk/spa-media/himfl2em/digital-strategy_reimagined_v1-0-2026_accessable.docx).
3. Department for Transport (2026). [Linking police and health data on road collisions: hospital admissions data](https://www.gov.uk/government/statistics/linking-police-and-health-data-on-road-collisions-feasibility-study/linking-police-and-health-data-on-road-collisions-hospital-admissions-data).
4. Ensign and others (2017). [Runaway Feedback Loops in Predictive Policing](https://arxiv.org/pdf/1706.09847). arXiv:1706.09847.
