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
| 3 | Thakali, Kwon and Fu (2015) | Mapping and scoring hotspots | First | Done |
| 4 | Fawcett and others (2017) | Predicting hotspots, chance | First | Done |
| 5 | Ensign and others (2017) | Feedback loops in policing | First | Done |
| 6 | Boulieri and others (2017) | Traffic exposure | Second | Done |
| 7 | Jaroszweski and McNamara (2014) | Weather | Second | Done |
| 8 | Ahmad, Wali and Khattak (2022) | Machine learning against count models | Second | Done |
| 9 | Roberts and others (2017) | Fair testing | Second | Done |
| 10 | Police Scotland (2022) | Police data ethics | Second | Done |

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

**1. What does the prediction accuracy index measure, and how can it mislead?**

The index compares two shares: the share of crashes inside the hotspots, and the share of the road network those hotspots cover.

Example from the paper, for all crashes with 400 m smoothing:

* Hotspots held 14,239 of 38,748 crashes, which is 36.7%.
* They covered 107.04 of 799.67 km of road, which is 13.4%.
* The index is 36.7 divided by 13.4, or about 2.75. The hotspots held 2.75 times more crashes than their share of road would suggest.

A score of 1 is no better than choosing roads at random. The score can mislead in several ways:

* **Same data used twice:** the paper found and scored its hotspots with the same 2003 to 2007 crashes. This shows how concentrated past crashes were, not how well the method predicts future ones.
* **Hotspot size matters:** choosing fewer, busier places can raise the score, so methods should be compared at the same size.
* **Traffic is ignored:** a busy road can score highly without being more dangerous per vehicle.
* **The unit changes the score:** the same hotspots score 2.75 by road length and 3.69 by area.

**2. Why did the authors use road length instead of area?**

Crashes happen on roads, and the authors argue that a road network is better described as lines than as an area. Area also includes places where a crash cannot happen, such as parks and buildings.

The numbers show why this matters. The hotspots covered 10.0% of the area but 13.4% of the road length, because they were in places with many roads. Scoring by area makes them look better than scoring by length.

**3. How does the choice of square size and smoothing distance change a map?**

* **Square size:** larger squares lose detail. Smaller squares show more detail but hold fewer crashes, so the results are less reliable. The authors chose 400 m to balance detail, sample size and computing time, and to allow for errors in crash locations.
* **Smoothing distance:** a short distance gives a map with more peaks and dips. A longer distance gives a smoother map.
* **A limit:** the authors say a smoothing distance smaller than the square is not useful, because each square is averaged anyway.
* **Their test:** 400 m and 800 m gave similar maps. The index for all crashes was 2.75 and 2.72. The gap was larger in the morning peak, at 2.74 and 2.13.

The authors did not test different square sizes, so this paper cannot tell us which size is best for Edinburgh.

**My notes**

**Data and place**

* **Location:** major highways in Hennepin County, Minnesota, USA, which includes Minneapolis.
* **Data:** 38,748 crashes from 2003 to 2007, on about 800 km of road.
* **Groups:** all crashes, morning peak (5,331), evening peak (7,712) and off-peak (25,705).

**Method**

* Kernel density estimation (KDE): spreads each crash over the area around it to make a smooth density map.
* Kriging: estimates values between known points, using how similar nearby places are.
* Both methods used 400 m squares. Hotspots were the top 10% of squares.
* The two methods were compared with the prediction accuracy index and by how far their hotspot lists agreed.

**Main result**

* Average index by road length: 3.07 for kriging, 2.93 for KDE at 400 m and 2.70 for KDE at 800 m.
* The authors say kriging scored higher in every case. Their own table shows one exception: in the morning peak, KDE at 400 m scored 2.74 by road length and kriging scored 2.68.
* The two methods agreed on only about 65% of hotspots on average, so the choice of method changes which places are flagged.
* Most hotspots were near intersections and interchanges.

**Limits**

* One county in the USA, and major highways only, so the results may not suit Edinburgh's city streets.
* No later period was used to test prediction.
* Every crash counts the same, whatever its severity.
* Traffic volume is not included.
* The methods were not compared with standard crash prediction models.
* The authors themselves question how reliable the index is.

**What this project will do because of it**

* Find hotspots with earlier years and score them on 2025, not on the same collisions.
* Fix the hotspot size before comparing methods: the highest-ranked squares that together hold 10% of road length.
* Report the index at 5%, 10% and 20% of road length.
* Test 250 m, 500 m and 1 km squares, because this paper does not answer that question.
* Use a density map to show patterns, but do not treat one method's map as the truth.
* Show traffic beside the score, so that busy roads are not simply labelled dangerous.

### 4. Fawcett and others (2017)

[A novel Bayesian hierarchical model for road safety hotspot prediction](https://doi.org/10.1016/j.aap.2016.11.021). Accident Analysis & Prevention, 99, 262-271.

**Why it matters:** It is the closest match to our main question: predicting future counts at possible hotspots.  
**Read:** Introduction, model idea, results and discussion. You can skip the detailed mathematics the first time. Newcastle University has a [free copy](https://outputs.ncl.ac.uk/articles/journal_contribution/A_novel_Bayesian_hierarchical_model_for_road_safety_hotspot_prediction/34309467). There is also chapter 5 of [the thesis by Matthews](https://dspace.ncl.ac.uk/jspui/bitstream/10443/5506/1/Matthews%20J%20T%202021.pdf), one of the authors.

**Questions to answer**

**1. What is regression to the mean, in your own words?**

Accident counts go up and down by chance. A site with an unusually bad year will probably have a more normal year next, even if nobody changes anything. For example, site 163 had 15 accidents in 2008 and about 6 in 2009. It works the other way too: site 677 had 0 accidents in 2008 but about 10 in 2009. If we choose hotspots from one bad year, we may spend money on sites that were just unlucky, and then wrongly credit the scheme when numbers fall.

**2. Why does the model give recent years more weight?**

Older counts tell us less about a site today, because its road layout may have changed since. The model treats older counts as more uncertain, so they influence the prediction less. They are not thrown away.

**3. How did the authors check their predictions against real counts?**

They built the model with 2004–2011 data, kept 2012 hidden, then predicted 2012 for all 734 sites and compared the predictions with the real counts. They also repeated the test with less data:

| Data used | Correlation (higher is better) | Mean squared error (lower is better) |
|---|---|---|
| 8 years (2004–2011) | 0.858 | 5.980 |
| 5 years (2007–2011) | 0.834 | 6.398 |
| 1 year (2011) | 0.795 | 8.757 |

The one-year version is essentially the standard empirical Bayes method. Using eight years cut the mean squared error by about 32% compared with it.

They also checked the ranges: the real count fell inside the 95% prediction interval 97.89% of the time. That is slightly more often than 95%, so the ranges may be a little wider than they need to be.

**My notes**

**Data and place**

* 734 sites in Halle, Germany, most of them (86%) at intersections.
* Yearly accident counts, 2004–2012, with 2012 kept for testing.
* An average of 3.1 to 3.7 accidents per site each year from 2004 to 2011.
* Site details such as traffic volume, speed limit and junction type.

**Method**

* An accident prediction model estimates the normal count for each type of site, including the citywide trend.
* A Bayesian hierarchical model adjusts this for each site's own level and trend.
* Older years are given more uncertainty.
* Sites can be ranked by their chance of passing a set number of accidents.

**Main result**

* Predictions matched the real 2012 counts well (correlation 0.858).
* More years of data gave better predictions.
* The chance of more than ten accidents in 2012 was 0.435 at site 309, but below 0.04 at the other three example sites.

**Limits**

* One city and one test year.
* Ranges for single sites can be wide: site 163's was 1 to 11.
* The model for similar sites is simple, as the authors say.
* It does not account for nearby sites affecting each other.
* It assumes none of the sites had been treated.
* Rankings can change with the threshold chosen.
* It is not compared with a simple guess, such as last year's count.
* Its sites have more accidents than our squares. Edinburgh's 500 m squares with at least one collision average only about 1 a year, so our predictions will probably be less certain.

**What this project will do because of it**

* Hide 2025, predict it from earlier years, then compare with the real counts.
* Use several years, not one, to find hotspots.
* Compare our predictions with simple guesses, such as last year's count and the average of past years.
* Include an empirical Bayes baseline, which pulls each square's count towards what is normal for the city.
* Give a range with each prediction, and check how often the real count falls inside it.
* Check whether we have traffic and road details for each square, because this model depends on them.

### 5. Ensign and others (2017)

[Runaway Feedback Loops in Predictive Policing](https://arxiv.org/pdf/1706.09847). arXiv:1706.09847.

**Why it matters:** It shows how sending police to predicted places can distort the data used for the next prediction.  
**Read:** Section 1, the start of section 3, section 3.4 and section 6.

**Questions to answer**

**1. What is the difference between a discovered incident and a reported one?**

A discovered incident is found by the police because an officer is there. A reported incident is brought to their attention by the public, for example by phone. The difference matters because discovered incidents depend on where officers are sent, while reported incidents mostly do not.

**2. Which type is a road collision? Could it be both?**

A road collision can be either, and a dataset can contain both. The paper does not discuss collisions, so this is our own reasoning. Most serious collisions are probably reported, because someone calls for help. A minor collision may only be recorded if an officer is nearby. Some collisions, such as a cyclist falling alone, may never be recorded at all.

Our own data gives a clue. In Edinburgh from 2021 to 2025, no officer attended the scene in 542 of 2,389 recorded collisions (23%). A patrol cannot have discovered those, so they must have been reported. The other 77% are unclear, because an officer who attended may have been called there.

| Recorded severity | Collisions | Officer attended |
|---|---|---|
| Fatal | 28 | 96% |
| Serious | 721 | 85% |
| Slight | 1,640 | 74% |

**3. What could go wrong if a hotspot map decided where officers patrol?**

It could create a feedback loop. More patrols in a hotspot could lead to more recorded minor collisions, which would make the same place look even worse on the next map. Places with fewer patrols could look safer than they really are. The map would then partly show where police looked, not only where collisions happen. The risk is probably smaller for serious collisions, because most are likely to be reported anyway.

**My notes**

**Data and place**

* Oakland, California, USA.
* Police incident data, with estimates of drug use based on national surveys.
* The tests are computer simulations, not a real police trial.

**Method**

* A simple "urn" model with two areas, and one officer sent to one area each day.
* What the officer finds changes where police are sent next.
* The authors tested discovered incidents alone, then discovered and reported incidents together.
* They also tested a fix on PredPol, a real prediction program.

**Main result**

* With discovered incidents only, the model sent all police to one area, although its fair share was about 57%.
* A small difference is enough to cause this. In the model, an area with an 11% crime rate ends up with all the police, and one with a 10% rate gets none.
* Adding reported incidents made the problem smaller, but did not remove it.
* The fix is to count fewer of the discovered incidents from areas that are patrolled often. With this fix, the urn model reached the correct split.
* With the fix, PredPol's results moved around the correct split, but still varied a lot. Without it, PredPol could still go wrong even with many reported incidents.

**Limits**

* The model is very simple: two areas and one officer.
* It assumes that recorded incidents follow the true crime rate, which may not be true in real life.
* Different types of crime may be reported differently, and this was not tested.
* It keeps the true crime rate fixed. For roads, patrols might also prevent some collisions, which would work against the loop. This is our own reasoning, not the paper's.
* It is about crime in one US city, not road collisions in Edinburgh.

**What this project will do because of it**

* State clearly that our map shows recorded collisions, not all collisions.
* Not recommend using the map alone to decide where officers patrol.
* Suggest using the map to check road design and safety instead.
* Compare the map for serious collisions with the map for all collisions, because minor ones may depend more on police presence.
* Look for signs that recording differs between areas, by comparing how often an officer attended (`did_police_officer_attend_scene_of_accident`) across the city.

### 6. Boulieri and others (2017)

[A space-time multivariate Bayesian model to analyse road traffic accidents by severity](https://bura.brunel.ac.uk/bitstream/2438/12019/3/Fulltext.pdf). Journal of the Royal Statistical Society Series A, 180(1), 119-139.

**Why it matters:** It turns British traffic counts into a measure of exposure for small areas.  
**Read:** The data section, especially traffic volume, then the discussion.

**Questions to answer**

**1. How is traffic volume calculated for each area?**

Traffic volume for each area is calculated by multiplying each road segment's length by its average daily traffic flow, then adding up the results for all the segments in that area. The areas are electoral wards. The authors used traffic counts from 2009 for every year, because they found that traffic was very stable over the period.

The formula printed in the paper seems to show a division, but the text says to multiply. Multiplying makes sense, because it gives the distance driven in the area.

**2. What do the authors do about roads with no traffic count?**

Road segments without a traffic count are given an estimated flow, based on the average of the neighbouring segments. However, the counts only cover motorways and A-roads. The paper does not clearly explain how small local roads were handled, so their traffic may be missing.

**3. How does taking traffic into account change what a high count means?**

Taking traffic into account helps to separate areas that have many collisions because of heavy traffic from areas with a genuinely higher risk for the amount of traffic. A high count alone may only mean that a road is busy. A quiet area with fewer collisions could have a higher rate. For example, wards with motorways had lower rates than the areas around them.

**My notes**

**Data and place**

* England, 7,932 electoral wards, 2005–2013.
* STATS19 police records of injury accidents, in two groups: slight, and serious or fatal.
* Traffic counts for motorways and A-roads from 2009.

**Method**

* Traffic volume is used as the measure of exposure, which turns accident counts into rates.
* A Bayesian model smooths the results, so areas with few accidents borrow information from their neighbours.
* Slight and serious accidents are modelled together, because they are related.

**Main result**

* Accidents fell from about 199,000 in 2005 to 139,000 in 2013.
* Areas with a high rate of slight accidents often had a high rate of serious ones too (correlation about 0.74).
* Slight accident rates were highest in big cities, especially central London.
* Serious accident rates were high in some northern cities, along the south coast and in some national parks.

**Limits**

* Traffic counts cover main roads only.
* One year of traffic data is used for all nine years.
* Walking and cycling levels are not included. This is our point: the paper only suggests that pedestrians and cyclists may help to explain high rates in cities.
* Some minor accidents are never reported to the police.
* The paper does not compare results with and without traffic, so it does not measure how much difference traffic makes.
* It covers England, not Edinburgh.

**What this project will do because of it**

* Estimate traffic for each square by multiplying road length by daily traffic, then adding up the segments.
* Show both the number of collisions and the rate for the amount of traffic.
* Mark squares where traffic is estimated or missing, especially those with mostly small roads.
* Use traffic data for each year where possible, because traffic changed during Covid.
* Not treat the rate as the risk for cyclists or pedestrians, because it is based on vehicle traffic.

**Checked on Edinburgh's traffic data**

Source: [DfT road traffic statistics for Edinburgh](https://roadtraffic.dft.gov.uk/local-authorities/29), checked on 25 December 2026.

* **Covid:** daily traffic on major roads fell from about 5.1 million vehicle-km in 2019 to 3.7 million in 2020. It rose by about 16% from 2021 to 2025, so using one year for all five would be misleading.
* **Few counts:** about 100 locations have a figure each year, and only about 10 of them are on minor roads. In 2025, 34 of 97 figures were counted and the rest were estimated.
* **Gaps:** only 84 of the 491 squares with a collision (17%) contain one of these locations in any of the five years.
* **Why it matters:** about 54% of Edinburgh's collisions were on B, C or unclassified roads, where traffic is mostly unknown.

### 7. Jaroszweski and McNamara (2014)

[The influence of rainfall on road accidents in urban areas: A weather radar approach](https://research.birmingham.ac.uk/files/16369414/Jaroszweski_Influence_rainfall_road_accidents_Travel_Behaviour_Society_2014.pdf). Travel Behaviour and Society, 1(1), 15-21.

**Why it matters:** It tests rain against British collision data by comparing wet periods with matching dry ones.  
**Read:** The matched-pairs method, the results table and the discussion.

**Questions to answer**

**1. Why compare each wet period with a dry one a week apart?**

It keeps the weekday, time of day, traffic levels, daylight and travel patterns as similar as possible, so that the main difference is the rain. For example, a rainy Tuesday morning is compared with a dry Tuesday morning one week before or after. However, the authors assume that traffic was similar. They did not measure it.

**2. Manchester and London gave different results. What reasons do the authors give?**

Using radar data, accidents were 82% higher in the rain in Manchester, but about the same in London (3% lower). The authors suggest these reasons:

* London's traffic is slower and more congested, so there may be fewer high-speed accidents in the rain.
* London has more public transport, so people may switch to it when it rains.
* London had only a small number of matched pairs, so the result may be less reliable.
* Manchester is wet, with 141 rain days a year. We might expect its drivers to be used to rain, but the authors suggest that rain is so common that drivers may not see it as a hazard.

These are possible explanations. The authors did not test them.

**3. How far should we trust results from so few pairs?**

We should treat them cautiously, not as definite evidence. With so few pairs, a few unusual days could change the result. The London radar result is based on only 15 pairs. The paper gives no confidence intervals or significance tests, so it does not show how uncertain the results are. The authors themselves say the samples are relatively small.

**My notes**

**Data and place**

* Manchester (the Greater Manchester urban area) and Greater London, 2008–2011.
* STATS19 police accident records.
* Hourly rainfall from weather radar (5 km squares) and from one rain station in each city.
* Weekdays only, 07:00–20:00, without public holidays.

**Method**

* Matched pairs: each rainy 3-hour period is compared with a dry one exactly one week before or after.
* The relative accident rate (RAR) is accidents in the rain divided by accidents in the dry.
* The results from radar and from single rain stations are compared.

**Main result**

| City and rain data | Pairs (Table 2) | Accidents, rain / dry | RAR | 95% range (our calculation) |
|---|---|---|---|---|
| Manchester, station | 45 | 111 / 74 | 1.50 | 1.12 to 2.01 |
| Manchester, radar | 26 | 80 / 44 | 1.82 | 1.26 to 2.63 |
| London, station | 32 | 393 / 334 | 1.18 | 1.02 to 1.36 |
| London, radar | 15 | 176 / 181 | 0.97 | 0.79 to 1.20 |

* Rain was linked to more accidents in Manchester, but the London result was unclear.
* The way rain is measured changes the result.
* The ranges are not in the paper. We worked them out from the accident counts, using a simple method that assumes accidents happen independently, so the true uncertainty is probably larger. Only the London radar range includes 1, which means no clear effect.

**Limits**

* There are few matched pairs, and no confidence intervals.
* The number of pairs does not match. For Manchester radar, the text says 32 and Table 2 says 26. For the London station, the text says 26 and Table 2 says 32. The numbers may have been swapped.
* Traffic was assumed to be similar, not measured.
* All levels of severity were combined, and different amounts of rain were not compared.
* Ice and other weather were not removed.
* Only two English cities were studied, so the results may not apply to Edinburgh.

**What this project will do because of it**

* Compare wet and dry periods on the same weekday and at the same time of day.
* Leave out public holidays.
* Report the number of pairs and a confidence interval with every result.
* Use as many years as possible, to get more pairs.
* Not assume that Manchester's or London's result applies to Edinburgh.
* Say clearly where our rain data comes from, because one station may not show the rain across the whole city.
* Use a count model of every hour, wet and dry, as the main method, and matched pairs only as a check. Edinburgh averages about 0.3 recorded collisions in a 3-hour weekday daytime period, so 100 pairs would give only about 28 collisions on each side. That is too few to detect a moderate effect.

### 8. Ahmad, Wali and Khattak (2022)

[Heterogeneous Ensemble Learning for Enhanced Crash Forecasts](https://arxiv.org/pdf/2207.10721). arXiv:2207.10721.

**Why it matters:** It compares count regression with machine learning, and tests on a later year.  
**Read:** The data split, the table of test results and the limitations.

**Questions to answer**

**1. Did every machine learning model beat the count models?**

No. Random forest, gradient boosting and the combined models all beat both Poisson and negative binomial regression on the 2017 test data. The single decision tree did not. It was worse than Poisson on both error measures, and it beat negative binomial on only one of them (RMSE).

**2. Why do the authors split the data by year?**

They want to use past data to predict future crashes, as we would in real life, and to reuse the model when new data arrives. They train the models on 2013–2015, use 2016 to train the final combined model, and test on 2017. A further benefit, which the authors do not mention, is that this avoids testing on the same years used for training, which would make the results look better than they really are. The same road segments are used every year, so the test shows how well the models predict a later year, not new places.

**3. What would you compare that they did not?**

I would compare the models with a simple baseline that uses only past crash counts, such as last year's count or the average of earlier years. This would show whether the more complex models are really better than a simple guess. The authors did not test this, and they did not use past crashes as a predictor.

**My notes**

**Data and place**

* Tennessee, USA, 2013–2017.
* 304 segments of five-lane urban and suburban main roads, taken from a random sample.
* An average of about 11 crashes per segment per year, including crashes where nobody was hurt. British collision data covers injury collisions only.
* Predictors include traffic, segment length, driveways and distance to roadside objects.

**Method**

* Count models: Poisson and negative binomial regression.
* Machine learning models: single decision tree, random forest and gradient boosting.
* Stacking: the predictions from all five models are combined by a final model.
* The models are compared by their errors on 2017 data (RMSE and MAE).

**Main result**

| Model | RMSE | MAE |
|---|---|---|
| Poisson | 10.123 | 6.315 |
| Negative binomial | 11.118 | 6.589 |
| Single decision tree | 10.251 | 6.757 |
| Random forest | 9.023 | 5.951 |
| Gradient boosting | 8.894 | 5.863 |
| Best combined model (random forest) | 8.312 | 5.383 |

* Lower numbers are better.
* Most machine learning models beat the count models, but not all.
* The best combined model had errors 6.54% (RMSE) and 8.19% (MAE) lower than gradient boosting, the best single model.

**Limits**

* There is no comparison with past crash counts.
* Only one test year was used.
* There are no confidence intervals or tests to show whether the differences are reliable.
* The authors assume that patterns stay the same from year to year.
* It covers one type of road in one US state, so the results may not apply to Edinburgh.

**Checked on Edinburgh's collision data**

We predicted 2024 from 2021–2023 for the 419 squares (500 m) that had at least one collision in those three years. We did not use 2025, because it is kept for the final test.

| Simple prediction for 2024 | RMSE | MAE |
|---|---|---|
| Last year's count (2023) | 1.47 | 0.97 |
| Average of 2021–2023 | 1.18 | 0.85 |
| No collisions anywhere | 1.84 | 1.01 |

* These squares had about 1 collision each in 2024, and half had none. The errors cannot be compared with Tennessee's, where segments had about 11 crashes a year.
* The three-year average beat last year's count on both measures. Its top 42 squares (10%) also held more of the city's 2024 collisions: 30%, against 24% for last year's count.
* On MAE, predicting no collisions anywhere looks almost as good as using last year's count. MAE can therefore reward a useless model when most counts are 0 or 1.

**What this project will do because of it**

* Train on earlier years and test on 2025.
* Compare every model with simple baselines: last year's count and the average of earlier years. The average is the harder one to beat.
* Use past collision counts as a predictor.
* Include a count model as well as machine learning, and not assume that machine learning will win.
* Report both RMSE and MAE, and show how uncertain the differences are.
* Never choose a model on MAE alone. The main measure stays the share of next year's collisions found in the hotspots.
* Use a complex model only if it clearly beats the simple baseline.

### 9. Roberts and others (2017)

[Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure](https://www.biometrie.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf). Ecography, 40, 913-929.

**Why it matters:** It explains why random test sets make maps and forecasts look better than they are.  
**Read:** The introduction, the parts on spatial and temporal blocks, and Box 1.

**Questions to answer**

**1. Why are neighbouring squares a problem in a random split?**

Neighbouring squares share spatial patterns, such as the same main road or similar traffic. In a random split, a test square often has neighbours in the training data, so the training data can be very similar to the test data. The model can do well by copying nearby squares, which makes its accuracy look better than it really is.

**2. How large should a block be?**

Blocks should be at least as large as the distance over which the model's errors are still similar (the spatial autocorrelation range). The authors advise measuring this distance on the raw data first, because a model that has learned the local pattern too closely can hide it. In the paper's own simulation, blocks had to be much larger than this. However, blocks should not be larger than needed. Very large blocks leave less training data and force the model to predict for conditions it has not seen, which can make the error look too high. There is no single correct size, so it should be measured from the data and checked with several block sizes.

**3. What does this mean for our test on 2025 and on unseen parts of the city?**

Testing on 2025 assesses prediction into a future year, for squares the model already knows. Spatially blocked testing assesses prediction in areas the model has not seen. Both are needed, because they evaluate different types of generalisation. A good result on 2025 does not prove that the model works in new areas.

**My notes**

**Data and place**

* This is a methods paper, not a road safety study.
* It uses computer simulations and ecology examples, including elk in Alberta, Canada, and Douglas-fir trees in western North America.

**Method**

* It compares random cross-validation with block cross-validation, where groups of related data are kept together.
* Box 1 uses 100 simulated landscapes, so the authors can compare each method with the true error.
* It also tests leaving a gap (buffer) around each test point.

**Main result**

* Random splits gave errors that were too low.
* Blocks and buffers gave errors much closer to the true error.
* In Box 1, blocks had to be much larger than the autocorrelation range.
* The authors recommend blocking wherever the data has this kind of structure, even when the model's errors show no visible pattern.

**Limits**

* Blocking can make the error look too high if the model has to predict for unfamiliar conditions.
* There is no fixed rule for block size.
* Blocking cannot give independent tests if nearby places stay similar across more than half of the study area.
* The examples are from ecology, not road collisions.

**Checked on Edinburgh's collision data**

We used the 464 squares (500 m) with at least one collision in 2021–2024. We did not use 2025, because it is kept for the final test.

* Nearby squares do have similar counts. The similarity (Moran's I) is 0.55 for squares that touch, 0.16 at about 2 km, and close to 0 at about 4 km.
* We then predicted each hidden square's four-year count from its five nearest training squares, and compared this with simply using the city average.

| How the hidden squares were chosen | Error (RMSE), five nearest squares | Error (RMSE), city average | Improvement |
|---|---|---|---|
| At random | 3.56 | 4.47 | 20% |
| In 2 km blocks | 4.03 | 4.51 | 11% |
| In 4 km blocks | 4.47 | 4.56 | 2% |

* With a random split, copying the neighbours looks 20% better than the city average. With 4 km blocks, almost all of that disappears.
* The city's collision squares cover about 24 km by 15 km, so 4 km is well under half of the area. However, it gives only about 22 blocks, so results will vary with how the blocks are drawn.

**What this project will do because of it**

* Not use a random split of squares as the main test.
* Test on 2025 to check prediction into a future year.
* Hide whole blocks of neighbouring squares to check prediction in unseen areas.
* Measure how far similarity between squares extends in Edinburgh, then choose the block size. Our first estimate is 4 km, to be measured again on the errors of the real models.
* Try several block sizes (such as 2, 4 and 6 km) and report how the results change.
* Repeat the block test with the blocks drawn in different positions, because there are only a few of them.
* Report the two tests separately, and say what each one shows.

### 10. Police Scotland (2022)

[Data Ethics Governance Framework, version 1.2, marked draft](https://www.spa.police.uk/spa-media/gy1f5bnj/rep-c-20220422-item-5-2-data-ethics-governance-framework.pdf). Paper to the Scottish Police Authority, 4 May 2022.

**Why it matters:** It shows the questions a Scottish police data project would be expected to answer.  
**Read:** The five themes, the 11 triage questions and the problem identification stage.

**Questions to answer**

**1. Which triage questions would score highest for a collision hotspot tool?**

It depends on how the tool is used. For road safety work, data quality would score highest. The framework gives High to incomplete data, and many cyclist injuries never reach the police records. The effect on different groups would be Medium, because some people and areas may be missing from the data. If the tool were used to send patrols, novelty and public concern would probably be High too. Intrusiveness, civil liberties and the effect on different groups would also score higher, because some communities could be watched and stopped more than others.

**2. Who has to agree before a project moves forward?**

The Senior Responsible Owner (SRO) decides whether a project moves past problem identification, based on a business case. The Ethics Advisory Panels and the Data-driven Technology Oversight Group give advice, but they do not make the decision. From the design stage, an Independent Data Ethics Group also gives advice. Later, before a tool is used for real, the Chief Constable or senior leaders must also approve it, depending on its scale, and the details must be made public.

**3. Is there a newer version?**

I could not find a newer published version of the full framework. The 2022 document is a draft, but the triage is in use. A [December 2022 report to the Scottish Police Authority](https://spa.police.uk/publication-library/policing-in-a-digital-world-programme-update-7-december-2022/data-ethics) says the triage process has been implemented, and a [July 2026 article](https://emergencyservicestimes.com/2026/07/03/moving-data-ethics-into-the-mainstream-of-policing/) says Police Scotland still uses an 11-question triage. Scottish Government reports from 2023 also discuss the framework. An [October 2024 reply from Police Scotland](https://www.scotland.police.uk/access-to-information/freedom-of-information/disclosure-log/disclosure-log-2024/october/24-2299-data-governance-framework/) says it has a data ethics framework with an oversight group (then in a trial phase) and an independent ethics group, but gives no version number. There may be a newer version that is not public, so I cite this one as "version 1.2, draft, 2022" and not as the current version.

**Our triage scores**

| # | Question | Road safety use | If used for patrols | Reason |
|---|---|---|---|---|
| 1 | Scale | Medium | Medium | Covers one city |
| 2 | Step-change | Low | Medium | Uses existing data, but patrols would change practice |
| 3 | Human decision-making | Medium | Medium, or High if automatic | Informs people's decisions |
| 4 | Novelty | Medium | High | Predictive policing has had problems elsewhere |
| 5 | Data type and purpose | Medium, or Low once we only use counts per square | Medium | Public data with no names, but the exact place, time, age and sex could point to a real person |
| 6 | Data quality | High | High | Many cyclist injuries are never reported, and the framework scores incomplete data as High |
| 7 | Data sharing | Low | Medium, or High if personal records are combined | We only use open data, so nobody shares records with us |
| 8 | Intrusiveness | Low | Medium, or High if people are stopped | The framework lists in-person police interventions as High |
| 9 | Civil liberties and privacy | Low | Medium | Same reason as question 8, with a person always deciding |
| 10 | Public concern | Low | High | Several sources raise concerns about predictive policing |
| 11 | Effect on different groups | Medium | Medium to High | Some groups protected by equality law (such as age, sex, race or disability) could be affected more |

These are our own scores, not an official assessment.

* **Question 6:** the severity recording change in 2019 does not affect our data, because all of Edinburgh's 2021–2025 collisions use the same system. Missing reports are the real problem.
* **Question 11:** the framework means groups protected by the Equality Act. Cyclists and poorer areas are not on that list, so we will report on them separately.

**My notes**

**Data and place**

* A governance document for policing in Scotland. It does not analyse any data.
* Version 1.2, dated 13 April 2022.

**Method**

* Five themes: value and impact; effectiveness and accuracy; necessity and proportionality; transparency and explainability; reliability and security.
* 11 triage questions, each scored Low, Medium or High.
* Five stages: problem identification, design, development, testing and deployment.

**Main result**

* There is no total score. People must use their judgement, and a project with few High scores can still be high-risk.
* Good data, a clear benefit and a plan to reduce risks are needed before a project moves past the first stage.
* Impact assessments are needed for data protection, equality and human rights, and communities.

**Limits**

* It is a draft from 2022, and there may be a newer version that is not public.
* The scores depend on judgement, so different people could score the same tool differently.
* It covers data tools in general, not collision hotspot maps.

**Checked on Edinburgh's collision data**

* Each of the 2,389 collisions has its own combination of date, time and location, and the casualty file adds age and sex. Someone who knows about a collision could recognise the person in it, even without a name.

**What this project will do because of it**

* State that the tool is for road safety, not for deciding patrols.
* Include the triage table in our ethics note.
* Score the tool again if its purpose or data changes.
* Make sure a person checks the results before any decision is made.
* Explain clearly what the data cannot show.
* Show only counts per square on any public map, never single collisions with a date, age or sex.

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
