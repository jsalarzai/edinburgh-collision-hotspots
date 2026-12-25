# Reading guide and notes

Ten sources for Phase 2, in reading order. The first five matter most, so start there. You do not need to read every page: each source lists the sections to read.

**How to use this file**

1. Read the questions for a source before you open it.
2. Read the sections listed, then fill in the notes in your own words. Two or three short lines each are enough.
3. Finish with the most important line: what this project will do because of the source.
4. If you copy a sentence, put it in quotation marks and add the page number.

## Reading list

| # | Source | Topic | Priority | Status |
|---|---|---|---|---|
| 1 | Kokka and others (2024) | Edinburgh context | First | Done |
| 2 | Department for Transport (2026) | Missing data | First | Done |
| 3 | Thakali, Kwon and Fu (2015) | Mapping and scoring hotspots | First | To do |
| 4 | Fawcett and others (2017) | Predicting hotspots, chance | First | To do |
| 5 | Ensign and others (2017) | Feedback loops in policing | First | To do |
| 6 | Boulieri and others (2017) | Traffic exposure | Second | To do |
| 7 | Jaroszweski and McNamara (2014) | Weather | Second | To do |
| 8 | Ahmad, Wali and Khattak (2022) | Machine learning against count models | Second | To do |
| 9 | Roberts and others (2017) | Fair testing | Second | To do |
| 10 | Police Scotland (2022) | Police data ethics | Second | To do |

## Notes

### 1. Kokka and others (2024)

[Effect of 20 mph speed limits on traffic injuries in Edinburgh, UK: a natural experiment and modelling study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11187370/). Journal of Epidemiology and Community Health, 78(7), 437-443.

**Why it matters:** It uses the same collision data, for the same city.  
**Read:** Methods, results and limitations.

**Questions to answer**

**1. Which local changes could make Edinburgh's collision numbers rise or fall?**

Changes in speed limits, traffic enforcement, traffic volume, walking and cycling levels, and other local road safety policies could all affect collision and casualty numbers. For example, lower speeds or stronger enforcement would be expected to reduce collisions, while increased traffic could increase them. Wider changes, such as Scotland's drink-driving law, could also influence the trend. The 2019 police reporting change is different because it affects how injuries are classified as slight or serious, rather than necessarily reflecting a real change in road safety.

**2. How did the authors separate the effect of 20 mph limits from the general trend?**

The authors compared streets where the speed limit changed with streets that remained at 30 mph, and Edinburgh implementation zones with matched zones elsewhere in Scotland. Both comparisons used a difference-in-differences approach, comparing the change in the intervention group with the change in the comparison group. They also modelled the earlier citywide casualty trend and projected it forward to estimate what might have happened without the intervention. The simulation model serves a different purpose: it estimates how much of the injury reduction could be explained by changes in speed and traffic volume alone.

**3. If we add data from before 2021, which two changes would we have to handle?**

* **The phased 20 mph rollout (2016–2018):** Account for the different implementation dates rather than treating the intervention as a single event.
* **The 2019 injury severity reporting change:** Consider its effect on the classification of slight and serious injuries. Total casualty numbers are unaffected by this reclassification ([Transport Scotland, 2023](https://www.transport.gov.scot/publication/reported-road-casualties-scotland-2023/supporting-information/)), but severity-specific figures need careful handling across the reporting change.
    
**My notes**
**Data and place**

* **Location:** Edinburgh, Scotland, UK.
* **Intervention:** Phased introduction of 20 mph speed limits across seven implementation zones, 31 July 2016 to 5 March 2018.
* **Data source:** STATS19 police-recorded collision and casualty data, linked to road segments and zones using GIS.
* **Study period:** Three years before the rollout began. The abstract describes about three years of follow-up, but the paper reports 1.83 years for road segments and 2.42 years for the citywide trend.
* **Comparisons:**
   1. Roads changing from 30 to 20 mph vs roads remaining at 30 mph.
   2. Edinburgh implementation zones vs matched control zones elsewhere in Scotland.
   3. Observed citywide casualties vs casualties predicted from the earlier trend.

**Method**

* Natural experiment evaluating a citywide speed limit change.
* Difference-in-differences comparisons at road and zone level.
* Generalised additive model (GAM) to account for the existing trend and seasonality.
* Simulation model to predict injury reductions from changes in speed and traffic volume.
* Several methods used together to check whether the findings agree.

**Main result**

* **Roads:** Casualties fell 10 percentage points more on roads changed to 20 mph than on 30 mph roads (95% CI 0 to 19). The interval reaches 0, so this evidence is weaker.
* **Zones:** Casualties fell 20 percentage points more in implementation zones than in control zones (95% CI printed as 8 to 22, possibly a misprint: recalculating from the paper's table gives about 8 to 32).
* **Collisions on roads:** Collisions fell 8 percentage points more on roads changed to 20 mph than on 30 mph roads (95% CI -2 to 18). The interval includes 0, so this is not clear evidence.
* **Collisions in zones:** Collisions fell 22 percentage points more in implementation zones than in control zones (95% CI 2 to 40).
* **Citywide:** Casualties were 17% lower than predicted from the earlier trend (95% CI 13% to 22%).
* **Simulation:** Speed and volume changes predicted a casualty reduction of about 10% (95% CI 2% to 18%).
* The observed reduction exceeded the modelled one. Possible explanations include a wider network effect, more careful driving or other city-specific changes.

**Limits**

* STATS19 under-records collisions and, to a lesser extent, injuries.
* No walking and cycling data were available, so changes in active travel may confound the results.
* Scotland's drink-driving law change may have influenced the citywide trend.
* Police severity recording changed in 2019, affecting slight and serious classifications.
* Other Edinburgh-specific policies may have contributed to the reduction.
* The follow-up period is reported inconsistently.
* As a natural experiment, the study cannot rule out all alternative explanations.

**What this project will do because of it**

* Use 2021 to 2025 data, which starts after the 2016–2018 rollout and the 2019 recording change, so neither splits our study period.
* Use speed limit to help predict collisions, not to claim that it causes them.
* If we add pre-2021 data, mark the periods before, during and after the 2016–2018 rollout.
* Avoid comparing unadjusted slight and serious counts across the 2019 recording change.
* Keep collisions, casualties and injury severity separate.
* Account for existing trends rather than relying on a simple before-and-after comparison.
* Consider traffic volume, active travel, other local policies and, if the data goes back far enough, the drink-driving law change.
* Interpret any estimated effect cautiously because of possible confounding.


### 2. Department for Transport (2026)

[Linking police and health data on road collisions: hospital admissions data](https://www.gov.uk/government/statistics/linking-police-and-health-data-on-road-collisions-feasibility-study/linking-police-and-health-data-on-road-collisions-hospital-admissions-data). Official statistics, feasibility study.

**Why it matters:** It shows which casualties are likely to be missing from police data.  
**Read:** The main findings, the results by road user type, and the limitations.

**Questions to answer**

**1. Which road users are most likely to be missing, and what would that do to a hotspot map?**

Pedal cyclists were the least likely road user group to have hospital admission records linked to police data. Only 23% of cyclist hospital records linked to STATS19, compared with 61% for pedestrians, 55% for car occupants and 52% for motorcyclists.

The linkage rate depended strongly on the type of collision: 64% for cyclists in collisions with a motor vehicle, but only 4% where nothing else was hit.

If a hotspot map is based only on STATS19, some locations may appear safer for cyclists than they really are. This could mean:

* Cyclist injury hotspots are underrepresented.
* Areas with many single-cyclist collisions appear to have fewer casualties.
* Hotspots dominated by pedestrians or car occupants are more completely represented.

The map would lean towards places where cyclists are hit by motor vehicles, and miss places where they fall, for example because of a poor surface.

**2. Why is a record that does not link not always an unreported collision?**

The study matched records using characteristics such as age, sex, date of collision and admission, road user type and postcode information. It used probabilistic matching because the police and hospital datasets do not share a unique identifier.

A hospital record that does not link to STATS19 could mean several things:

* The collision was never reported to the police.
* The hospital record relates to an incident outside the scope of STATS19, such as one that did not happen on a public highway.
* Information such as age, date, postcode or road user type was incomplete or inconsistent.
* The matching process failed to identify a genuine link.
* The hospital record was incorrectly coded as a road traffic injury.

An unmatched hospital record is therefore not proof of an unreported collision. Linkage rates give an indication of how complete police data is, not an exact measure.

**3. The study covers England. What can we fairly say about Edinburgh?**

The study provides useful evidence that STATS19 may underrepresent some road casualties, particularly pedal cyclists and people in collisions where no other vehicle was involved. However, the data cover England, not Edinburgh or Scotland.

We can reasonably use the findings to:

* Recognise that Edinburgh's police collision data may be incomplete.
* Be particularly cautious when interpreting cyclist collision hotspots.
* Identify potential limitations in police-only collision analysis.

Older Transport Scotland analysis points the same way: from 1997 to 2005, police counts of killed or seriously injured pedal cyclists were only about 30% of hospital admissions ([Reported Road Casualties Scotland 2010, Article 2](https://www.transport.gov.scot/publication/reported-road-casualties-scotland-2010/j199237-07)). This compares totals rather than linked records, so it is not directly comparable with the 23%.

Our own data fits this pattern. Of 562 cyclist casualties recorded in Edinburgh from 2021 to 2025, only 14 (2.5%) were in collisions that involved a single bicycle and no other vehicle. This is consistent with missing falls, but it does not prove them.

We cannot assume that Edinburgh has the same linkage or reporting rates as England. The study identifies a likely limitation of the data, rather than measuring Edinburgh's own level of under-reporting.

**My notes**

**Data and place**

* **Geography:** England.
* **Data sources:** STATS19 police-recorded road casualty data and Hospital Episode Statistics (HES) admitted patient care records.
* **Time period:** 2000–2024.
* **Population:** Hospital inpatients with road traffic injuries, compared with police-recorded casualties.
* **Purpose:** Assess the completeness of police collision data and investigate which casualty groups are less likely to be recorded.

**Method**

* Probabilistic record linkage, because the datasets do not share a unique person-level identifier.
* Records matched using variables such as age, sex, collision and admission date, road user type and postcode information.
* Linkage rates used as an indicator of police reporting completeness for hospitalised casualties.
* Results examined by road user type, collision type and injury characteristics.

**Main result**

* Around 48% of HES road traffic inpatient records linked to STATS19, after the weakest matches were removed.
* Pedestrians had the highest linkage rate, at 61%.
* Pedal cyclists had the lowest linkage rate, at 23%, suggesting greater underrepresentation in police data.
* Cyclist linkage was 64% in collisions with a motor vehicle, but 4% where nothing else was hit.
* A higher number of injuries and longer hospital stays were associated with a greater likelihood of linkage.
* **Severity:** Police recorded 35% of the linked hospital inpatients as only slightly injured, or 28% where forces used injury-based recording.
* **Over time:** Linkage fell from 49% in 2000 to 42% in 2024. After allowing for other factors, such as short hospital stays, the authors found no clear change in how complete police data is.
* Police data alone may not fully represent road casualty patterns.

**Limits**

* This is a feasibility study, and the linkage method is still being developed.
* Probabilistic linkage can produce false matches and miss genuine matches.
* A record that does not link is not necessarily an unreported collision.
* HES records may include incidents outside the scope of STATS19 or records with incorrect cause-of-injury coding.
* HES does not record collision location.
* Hospital admissions do not capture all road injuries, particularly less serious injuries that do not require admission.
* The study covers England, so its linkage rates cannot be assumed to apply to Edinburgh.

**What this project will do because of it**

* Map cyclist collisions separately, with a note that single-bicycle falls are probably missing.
* Treat "slight" as the police record, not proof of a minor injury, and avoid ranking places by severity alone.
* Acknowledge that police-only hotspot maps may reflect reporting patterns as well as actual injury patterns.
* Recognise that STATS19 may underrepresent some road users, particularly pedal cyclists.
* Interpret cyclist hotspots cautiously, especially where single-cyclist collisions may be common.
* Avoid treating police collision counts as a complete measure of road injury risk.
* Use hospital data to understand which road users are missing, not where, because HES does not record collision location.
* Clearly distinguish evidence from England from conclusions about Edinburgh.

### 3. Thakali, Kwon and Fu (2015)

[Identification of crash hotspots using kernel density estimation and kriging methods: a comparison](https://link.springer.com/article/10.1007/s40534-015-0068-0). Journal of Modern Transportation, 23, 93-106.

**Why it matters:** It maps hotspots on 400 m squares and gives us a way to score them.  
**Read:** Method, the prediction accuracy index, and the conclusions.

**Questions to answer**

- What does the prediction accuracy index measure, and how can it mislead?
- Why did the authors use road length instead of area?
- How does the choice of square size and smoothing distance change a map?

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

### 4. Fawcett and others (2017)

[A novel Bayesian hierarchical model for road safety hotspot prediction](https://doi.org/10.1016/j.aap.2016.11.021). Accident Analysis & Prevention, 99, 262-271.

**Why it matters:** It is the closest match to our main question: predicting future counts at possible hotspots.  
**Read:** Introduction, model idea, results and discussion. You can skip the detailed mathematics the first time. If the link asks for payment, read chapter 5 of [the thesis by Matthews](https://dspace.ncl.ac.uk/jspui/bitstream/10443/5506/1/Matthews%20J%20T%202021.pdf), one of the authors.

**Questions to answer**

- What is regression to the mean, in your own words?
- Why does the model give recent years more weight?
- How did the authors check their predictions against real counts?

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

### 5. Ensign and others (2017)

[Runaway Feedback Loops in Predictive Policing](https://arxiv.org/pdf/1706.09847). arXiv:1706.09847.

**Why it matters:** It shows how sending police to predicted places can distort the data used for the next prediction.  
**Read:** Section 1, the start of section 3, section 3.4 and section 6.

**Questions to answer**

- What is the difference between a discovered incident and a reported one?
- Which type is a road collision? Could it be both?
- What could go wrong if a hotspot map decided where officers patrol?

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

### 6. Boulieri and others (2017)

[A space-time multivariate Bayesian model to analyse road traffic accidents by severity](https://bura.brunel.ac.uk/bitstream/2438/12019/3/Fulltext.pdf). Journal of the Royal Statistical Society Series A, 180(1), 119-139.

**Why it matters:** It turns British traffic counts into a measure of exposure for small areas.  
**Read:** The data section, especially traffic volume, then the discussion.

**Questions to answer**

- How is traffic volume calculated for each area?
- What do the authors do about roads with no traffic count?
- How does taking traffic into account change what a high count means?

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

### 7. Jaroszweski and McNamara (2014)

[The influence of rainfall on road accidents in urban areas: A weather radar approach](https://research.birmingham.ac.uk/files/16369414/Jaroszweski_Influence_rainfall_road_accidents_Travel_Behaviour_Society_2014.pdf). Travel Behaviour and Society, 1(1), 15-21.

**Why it matters:** It tests rain against British collision data by comparing wet periods with matching dry ones.  
**Read:** The matched-pairs method, the results table and the discussion.

**Questions to answer**

- Why compare each wet period with a dry one a week apart?
- Manchester and London gave different results. What reasons do the authors give?
- How far should we trust results from so few pairs?

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

### 8. Ahmad, Wali and Khattak (2022)

[Heterogeneous Ensemble Learning for Enhanced Crash Forecasts](https://arxiv.org/pdf/2207.10721). arXiv:2207.10721.

**Why it matters:** It compares count regression with machine learning, and tests on a later year.  
**Read:** The data split, the table of test results and the limitations.

**Questions to answer**

- Did every machine learning model beat the count models?
- Why do the authors split the data by year?
- What would you compare that they did not?

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

### 9. Roberts and others (2017)

[Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure](https://www.biometrie.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf). Ecography, 40, 913-929.

**Why it matters:** It explains why random test sets make maps and forecasts look better than they are.  
**Read:** The introduction, the parts on spatial and temporal blocks, and Box 1.

**Questions to answer**

- Why are neighbouring squares a problem in a random split?
- How large should a block be?
- What does this mean for our test on 2025 and on unseen parts of the city?

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

### 10. Police Scotland (2022)

[Data Ethics Governance Framework, version 1.2, marked draft](https://www.spa.police.uk/spa-media/gy1f5bnj/rep-c-20220422-item-5-2-data-ethics-governance-framework.pdf). Paper to the Scottish Police Authority, 4 May 2022.

**Why it matters:** It shows the questions a Scottish police data project would be expected to answer.  
**Read:** The five themes, the 11 triage questions and the problem identification stage.

**Questions to answer**

- Which triage questions would score highest for a collision hotspot tool?
- Who has to agree before a project moves forward?
- Is there a newer version? Search before you cite this one as current.

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

## Already checked against our data

Two points from the reading affect this project directly, so they were tested on the downloaded file.

**Severity recording.** Police forces have been moving to a system where officers record the injury and the severity is worked out from it. This change affects trends.

| Collisions, 2021 to 2025 | Edinburgh | Great Britain |
|---|---|---|
| Recorded with the injury-based system in 2021 | 100% | 50% |
| Recorded with the injury-based system in 2025 | 100% | 87% |

Edinburgh severity can be compared across these five years. National severity needs the adjusted columns. Data from before 2021 may include the 2019 recording change in Scotland that Kokka and others describe.

**Prediction accuracy index.** This is the share of collisions inside the chosen hotspots, divided by the share of the area they cover. In the first check, 46 of 464 squares held 34% of the 2025 collisions, so the index is about 3.4. The 464 squares leave out places with no collisions in 2021 to 2024, so Phase 5 must recalculate it using every square that contains a road.

## Optional and later

- [Khattak and others (2024)](https://documentserver.uhasselt.be/bitstream/1942/42428/1/sustainability-16-01537-v2.pdf): tests whether hotspots stay hotspots over time. Useful in Phase 5.
- [Lum and Isaac (2016), To Predict and Serve?](https://academic.oup.com/jrssig/article/13/5/14/7029190): a short, readable article on bias in predictive policing. The PDF may need a subscription.
- [Mitchell and others (2019), Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993): the format for the Phase 7 model card.
- [ICO guidance on AI and data protection](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/about-this-guidance/) and the [Data and AI Ethics Framework](https://www.gov.uk/government/publications/data-ethics-framework/data-and-ai-ethics-framework): UK guidance for the ethics note.
