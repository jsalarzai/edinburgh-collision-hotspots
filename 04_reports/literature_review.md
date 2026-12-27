# Literature review: predicting road collision hotspots

**Status:** first version, December 2026.

## 1. The problem and why it matters

Road safety teams have limited money, so they look for the places where collisions are most likely. Fawcett and others [4] argue that teams should act before a site becomes a problem, not after. This means predicting future counts, not only mapping past ones. The Edinburgh study [1] adds a local warning: real changes also affect the numbers. After 20 mph limits were introduced between 2016 and 2018, citywide casualties were 17% lower than the earlier trend predicted, although other changes may have helped. Together, these studies show that a prediction for Edinburgh must allow for both chance and real change.

## 2. What the collision data can and cannot show

Four of the sources [1, 2, 6, 7] use the same type of police data, STATS19, and three of them show different weaknesses. The Edinburgh study [1] notes that some collisions and injuries are missing, and that severity recording changed in 2019. The hospital study [2] shows who may be missing. In England, only 23% of cyclists' hospital records linked to a police record, compared with 61% for pedestrians. An unlinked record is not always an unreported collision, and Edinburgh's figures may differ.

Boulieri and others [6] look at traffic instead. They compare collisions with traffic volume, and find that areas with motorways had lower rates than the areas around them. So a low count may mean missing records, while a high count may only mean a busy road.

## 3. Finding hotspots

Thakali and others [3] and Fawcett and others [4] define hotspots differently. The first study divides the map into 400 m squares, smooths past crashes into a density map, and calls the top 10% of squares hotspots. The second studies fixed sites, mostly junctions, and combines each site's history with what is normal for similar sites.

The density map is simpler, but it mainly describes the past. It also depends on the method: two mapping methods agreed on only about 65% of hotspots. The statistical model needs more data, such as traffic and speed limits, but it deals better with chance. One site had 15 accidents in 2008 but only 3 in 2011. This is regression to the mean: an extreme year is usually followed by a more normal one. Choosing hotspots from one bad year could therefore waste money.

## 4. Predicting hotspots

Machine learning does not always win. Ahmad and others [8] found that random forest and gradient boosting beat two count models, but a single decision tree had larger errors than the Poisson model. They did not compare any model with past crash counts alone, so we cannot tell whether the extra complexity was needed. Fawcett and others [4] found that more history helped: the correlation with real counts was 0.858 using eight years of data, but 0.795 using one.

Both studies tested their predictions on a later year, which is fairer than testing on the data used to build the model. However, they predicted for places the model already knew. Roberts and others [9] show why this matters. Nearby places are often similar, so a random split can make errors look too small. They recommend hiding whole blocks of neighbouring places. Testing on a later year and testing on unseen areas therefore answer different questions.

## 5. Weather

Only one source studies rain, so the evidence here is limited. Jaroszweski and McNamara [7] compared rainy periods with dry ones exactly a week apart. Using radar data, accidents were 82% higher in the rain in Manchester, but about the same in London. The authors suggest that London's slower traffic and better public transport may explain this, but they did not test it. London had only 15 pairs, and no confidence intervals were given. We should not assume that either result applies to Edinburgh.

## 6. Using predictions in policing

Ensign and others [5] show how predictions can damage their own data. If officers are sent to a predicted place, they record more incidents there, and the next prediction sends them back. In their simulation, one area received all the police, although its fair share was about 57%. Incidents reported by the public reduced this problem but did not remove it. Their study is about crime, so applying it to collisions is our own step. We expect the risk to be smaller for serious collisions, which are more likely to be reported.

Police Scotland's draft framework [10] approaches the same problem through questions. It asks about data quality, human decision-making and unequal effects on different groups. Both sources suggest that how a map is used matters as much as how accurate it is.

## 7. The gap this project addresses

In the sources reviewed here, none tests whether a model predicts Edinburgh's collision hotspots better than past counts alone. The Edinburgh study [1] measures the effect of a policy, while the prediction studies [4, 8] use other places. This project will test this on 2025 data and on unseen parts of the city.

## 8. What this means for the method

| Choice | Current plan | Reason | Source |
|---|---|---|---|
| Size of squares | 500 m, also tested at 250 m and 1 km | Close to the 400 m used before, but that study did not test other sizes | [3] |
| Baselines | Last year, average of past years, average pulled towards what is expected for the road length | One year can mislead, and past counts are a missing comparison. In our own check, the three-year average beat last year's count | [4, 8] and own check |
| Main measure | Share of 2025 collisions in the highest-ranked squares that together hold 10% of road length | The top 10% of squares can cover different amounts of road | [3] |
| Second measure | Prediction accuracy index at 5%, 10% and 20% of road length | Shows whether the result depends on where we draw the line. At 10%, the index is simply ten times the main measure | [3] |
| Test design | Train on earlier years, test on 2025 and on unseen areas | Each test answers a different question. In our own check, nearby squares stayed similar up to about 4 km, so blocks start at 4 km | [4, 8, 9] and own check |
| Traffic | Traffic flow multiplied by road length, with estimates marked | Separates busy roads from risky ones, but small roads may lack counts | [6] |
| Weather | Model every hour, wet and dry, including hours with no collisions. Compare wet and dry hours one week apart as a check | The model uses all the data. The pairs keep weekday, time and traffic similar | [7] and own reasoning |

"Own check" means a test on Edinburgh's 2021–2024 data, described in the [reading notes](reading_notes.md).

## References

1. Kokka and others (2024). [Effect of 20 mph speed limits on traffic injuries in Edinburgh, UK: a natural experiment and modelling study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11187370/). Journal of Epidemiology and Community Health, 78(7), 437-443.
2. Department for Transport (2026). [Linking police and health data on road collisions: hospital admissions data](https://www.gov.uk/government/statistics/linking-police-and-health-data-on-road-collisions-feasibility-study/linking-police-and-health-data-on-road-collisions-hospital-admissions-data).
3. Thakali, Kwon and Fu (2015). [Identification of crash hotspots using kernel density estimation and kriging methods: a comparison](https://doi.org/10.1007/s40534-015-0068-0). Journal of Modern Transportation, 23(2), 93-106.
4. Fawcett and others (2017). [A novel Bayesian hierarchical model for road safety hotspot prediction](https://doi.org/10.1016/j.aap.2016.11.021). Accident Analysis & Prevention, 99, 262-271.
5. Ensign and others (2017). [Runaway Feedback Loops in Predictive Policing](https://arxiv.org/pdf/1706.09847). arXiv:1706.09847.
6. Boulieri and others (2017). [A space-time multivariate Bayesian model to analyse road traffic accidents by severity](https://bura.brunel.ac.uk/bitstream/2438/12019/3/Fulltext.pdf). Journal of the Royal Statistical Society Series A, 180(1), 119-139.
7. Jaroszweski and McNamara (2014). [The influence of rainfall on road accidents in urban areas: A weather radar approach](https://research.birmingham.ac.uk/files/16369414/Jaroszweski_Influence_rainfall_road_accidents_Travel_Behaviour_Society_2014.pdf). Travel Behaviour and Society, 1(1), 15-21.
8. Ahmad, Wali and Khattak (2022). [Heterogeneous Ensemble Learning for Enhanced Crash Forecasts](https://arxiv.org/pdf/2207.10721). arXiv:2207.10721.
9. Roberts and others (2017). [Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure](https://www.biometrie.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf). Ecography, 40, 913-929.
10. Police Scotland (2022). [Data Ethics Governance Framework, version 1.2, draft](https://www.spa.police.uk/spa-media/gy1f5bnj/rep-c-20220422-item-5-2-data-ethics-governance-framework.pdf).
