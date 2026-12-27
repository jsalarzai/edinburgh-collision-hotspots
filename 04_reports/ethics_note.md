# Ethics note: collision hotspot prediction

**Status:** first version, December 2026. To be updated when the prediction model is built.

This is a learning project, not a formal assessment. The headings follow Police Scotland's draft framework [1].

## 1. Purpose and intended use

This tool predicts where recorded collisions may be highest in Edinburgh. Road safety staff could use it to choose places for a closer look, such as a site visit. A person must always make the decision. It must never decide where police patrol. This limit matters because Police Scotland's 2025–2027 strategy lists "predictive analytics for resource deployment" as a possible use of AI [2].

We scored the tool on the framework's 11 triage questions. For road safety use, only data quality scored High. For patrols, novelty and public concern would also score High. The full table is in the [reading notes](reading_notes.md).

## 2. Value and impact

Road users could benefit if dangerous places are checked earlier. A simple map of past collisions may work just as well, so we will compare them. If our model is not clearly better, we will recommend the simple map.

## 3. Effectiveness and accuracy

Collision numbers change by chance, so some predictions will be wrong. In our first check, the top 10% of squares by past average held about 30% of the next year's collisions, so most happened elsewhere. A place wrongly included could waste money. A place wrongly missed could stay dangerous. We will test on 2025 data and report the errors.

## 4. Necessity and proportionality

We need only location, date, time, severity and type of road user, plus road, traffic and weather data. We will leave out details such as age and sex, because the predictions do not need them. Age was used only once, to describe child casualties in the [findings summary](findings_summary.md). We will use area deprivation only to check whether errors are worse in some areas.

## 5. Transparency and explainability

Beside every prediction, users must see the likely range, the years of data used, the traffic level where it is known, and this warning: "Recorded collisions only. Some are missing."

## 6. Reliability and security

We use public data with no names. It is stored in the project's `01_data` folder on one computer and is not uploaded to GitHub. Even so, a small square with one serious collision could point to a real person. About 41% of Edinburgh's collision squares had only one or two collisions in five years. Any shared map will therefore show totals for several years, never single collisions. Very small counts will appear as "fewer than 3" and not as blank, so that the place does not look safe.

## 7. Possible harms

| Possible harm | Who is affected | How it could happen | What this project will do |
|---|---|---|---|
| Places with under-reported collisions look safe | Cyclists especially | In England, cyclists' hospital records link to police records least often (23%) [3] | Warn that "no records" does not mean "safe" |
| Busy roads are labelled dangerous only because they are busy | Residents and planners | Counts ignore traffic | Show traffic beside the count, and say where it is unknown |
| More patrols lead to more records, which lead to more patrols | Communities patrolled more | Officers record what they see where they are sent. Simulations based on US crime data show this loop [4] | State that it is not for patrols, and compare serious collisions with all collisions |
| A map gives a neighbourhood a bad name | Residents and businesses | "Hotspot" sounds like "bad area" | Name roads, not neighbourhoods |
| Users trust a prediction more than they should | All road users | One exact number looks certain | Show a range and past errors |
| Old data hides a recent change | People using a redesigned road | The model learns from the old layout | Ask users to check for recent changes |

## 8. When not to use this

- Do not use this to decide where officers patrol.
- Do not use this to say that a place is safe.
- Do not use this to judge the people who live in an area.

## References

1. Police Scotland (2022). [Data Ethics Governance Framework, version 1.2, draft](https://www.spa.police.uk/spa-media/gy1f5bnj/rep-c-20220422-item-5-2-data-ethics-governance-framework.pdf).
2. Police Scotland. [Digital, Data and Technology Strategy 2025–2027](https://www.scotland.police.uk/spa-media/himfl2em/digital-strategy_reimagined_v1-0-2026_accessable.docx).
3. Department for Transport (2026). [Linking police and health data on road collisions: hospital admissions data](https://www.gov.uk/government/statistics/linking-police-and-health-data-on-road-collisions-feasibility-study/linking-police-and-health-data-on-road-collisions-hospital-admissions-data).
4. Ensign and others (2017). [Runaway Feedback Loops in Predictive Policing](https://arxiv.org/pdf/1706.09847). arXiv:1706.09847.
