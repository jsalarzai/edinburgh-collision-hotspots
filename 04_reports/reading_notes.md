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
| 1 | Kokka and others (2024) | Edinburgh context | First | To do |
| 2 | Department for Transport (2026) | Missing data | First | To do |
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

- Which local changes could make Edinburgh's collision numbers rise or fall?
- How did the authors separate the effect of 20 mph limits from the general trend?
- If we add data from before 2021, which two changes would we have to handle?

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

### 2. Department for Transport (2026)

[Linking police and health data on road collisions: hospital admissions data](https://www.gov.uk/government/statistics/linking-police-and-health-data-on-road-collisions-feasibility-study/linking-police-and-health-data-on-road-collisions-hospital-admissions-data). Official statistics, feasibility study.

**Why it matters:** It shows which casualties are likely to be missing from police data.  
**Read:** The main findings, the results by road user type, and the limitations.

**Questions to answer**

- Which road users are most likely to be missing, and what would that do to a hotspot map?
- Why is a record that does not link not always an unreported collision?
- The study covers England. What can we fairly say about Edinburgh?

**My notes**

- Data and place:
- Method:
- Main result:
- Limits:
- What this project will do because of it:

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
