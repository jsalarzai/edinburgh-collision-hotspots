# Can machine learning find Edinburgh's next collision hotspots better than a simple average?

**Status:** draft, December 2026. The sections are added one at a time.

## 1. Introduction

### Why it is hard to choose

From 2021 to 2025, the police recorded 2,389 injury collisions in Edinburgh. In 749 of them, someone was killed or seriously injured. The city has about 2,000 km of road, so a road safety team cannot check every street. It must choose where to look first.

This choice is hard because the data is uncertain. The usual way is to rank places by their past collisions, but the ranking can mislead in three ways:

- **Chance.** Collision numbers go up and down, even when nothing changes. In one German study, a site had 15 accidents in 2008 but only 3 in 2011 [4]. A place that looks bad after one year may only have been unlucky.
- **Traffic.** A busy road can have many collisions without being more dangerous for each journey.
- **Missing records.** Some collisions never reach the police records. In England, only 23% of cyclists' hospital records could be linked to a police record [2].

### Why Edinburgh

We chose Edinburgh for three reasons. First, it has enough data to show patterns: about 480 recorded injury collisions a year. Second, one city is small enough to map and check properly. Third, there is a gap. One study measured the effect of Edinburgh's 20 mph limits on injuries [1], but none of the ten sources that we read tests how well its collision hotspots can be predicted.

### What we wanted to find out

We started with a simple question: can past collisions tell us where future collisions will happen? If they can, a second question follows. Is a simple ranking enough, or does machine learning do better? This gives the main question of the report:

> Can road, traffic and past collision data predict where Edinburgh's collisions will concentrate next year better than ranking places by past counts?

The short answer is that we found no clear improvement. In a final test on 2025, our final model and a simple average of past collisions each found 160 of the 469 collisions (34.1%) in 10% of the road length. An even simpler rule, looking only at motorways and A roads, found 42.1% with about the same length of road. A smaller test on new data, from January to June 2026, gave the same answers.

### Who this can help

This report is for road safety teams and researchers. If a simple method finds as many collisions as machine learning, a team can use the simple one. It is easier to explain to the public and easier to check. The project also shows how to test such a tool fairly before anyone uses it.

The project is about places, not people, and it is not an official tool.

## 2. Background

We read ten sources. This section explains what they found and what we did because of it. The [literature review](literature_review.md) has more detail.

### What police records can show

British collision data is called STATS19, and it comes from the police. It does not show everything. In England, 61% of pedestrians' hospital records could be linked to a police record, but only 23% of cyclists' records [2]. An unlinked record is not always an unreported collision, and Edinburgh may be different. Still, a map of police records may miss places where cyclists fall.

Records also need traffic data beside them. A study of England found that areas with motorways had lower collision rates than the areas around them, after allowing for traffic [6]. So a high count and a high risk are not the same thing.

### How other studies find hotspots

One study in the USA divided the map into 400 m squares and called the top 10% hotspots [3]. It compared two ways to draw the map, and they agreed on only about 65% of the hotspots. The method can change the answer.

A German study used fixed places, mostly junctions. It mixed the history of each place with what is normal for similar places, which reduces the effect of chance [4]. More history helped. With eight years of data, the predictions were closer to the real numbers than with one year (correlation 0.858 against 0.795).

### Does machine learning help?

Sometimes. In a study from Tennessee, random forest and gradient boosting had smaller errors than two standard count models, but a single decision tree did worse than one of them [8]. The authors did not compare the models with past collision counts alone. So we cannot tell if the more complex models were needed.

### How to test a prediction fairly

Both prediction studies [4, 8] tested on a later year, which is fairer than testing on the same data. But they predicted places that the model already knew. Nearby places are often similar, so a test can look better than it should. One solution is to hide whole areas from the model [9].

### Rain

The evidence is mixed. One study compared rainy periods with dry ones exactly one week apart. In Manchester, accidents were 82% higher in the rain, but in London they were about the same [7]. London had only 15 pairs, so this result is weak.

### Why predictions need care

Predictions can change the data that they learn from. If police go to a predicted place, they record more there, and the next prediction sends them back [5]. That study is about crime, not collisions, so using it here is our own step. Police Scotland's draft framework asks about data quality, human decisions and unfair effects on some groups [10].

### The gap, and what we did

None of the ten sources tests if a model can predict Edinburgh's hotspots better than past counts alone. This project tests it.

| What we read | What we did |
|---|---|
| One year of data can mislead [4] | Used the average of several years as the main simple method |
| Models were not compared with past counts alone [8] | Compared every model with simple methods |
| Nearby places are similar [9] | Tested on a new year, and also on hidden parts of the city |
| The method can change the hotspots [3] | Tried squares of 250 m, 500 m and 1 km |
| A high count may only mean a busy road [6] | Added traffic on main roads |
| Rain gave different results in two cities [7] | Tested rain with Edinburgh's own data |
| Predictions can change police records [5] | Say clearly that this is not for police patrols |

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
