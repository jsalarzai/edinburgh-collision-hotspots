# Can machine learning find Edinburgh's next collision hotspots better than a simple average?

**Status:** complete draft, December 2026. The user test of the dashboard is not done yet.

## Summary

**The question.** Road safety teams cannot check every street, so they must choose where to look first. Can road, traffic and past collision data predict where Edinburgh's collisions will concentrate next year better than a simple ranking of past collisions?

**What we did.** We used 2,389 injury collisions that the police recorded from 2021 to 2025. We divided the city into 975 squares of 500 m and compared three models with simple methods. Each method chose squares with 10% of the road length, and we counted how many of the next year's collisions happened there. We used 2025 for one final test, and January to June 2026 for one extra test.

**What we found.** Our best model was not clearly better than the simple average. In 2025, each of them found 160 of 469 collisions (34.1%). The difference was 0 points, with a 95% range from -4.1 to 3.7. Main roads alone found more, with 42.1%. The extra test gave the same answers. We also studied signs that a driver lost control. They were more common on faster roads, on wet or icy roads and late at night.

**What we recommend.** Use the simple average and look at main roads first, but do not use this as the only list. The numbers are counts and not risk, and some collisions are never recorded. The results must not be used to decide where police patrol.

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

To answer it well, we also asked five smaller questions:

1. Where and when do recorded collisions concentrate, and do the hotspots stay the same from year to year?
2. Do machine learning models predict next year's hotspots better than simple methods?
3. Are weather, time of day and season linked to the number of collisions?
4. How can we explain the predictions, and how uncertain they are, to people who are not data specialists?
5. What are the limits and the ethical risks of using this data for road safety and policing?

Section 5 answers questions 1 to 3, section 6 answers question 4, and sections 7 and 8 answer question 5.

The short answer to the main question is that we found no clear improvement.

### Who this can help

This report is for road safety teams and researchers. If a simple method finds as many collisions as machine learning, a team can use the simple one. It is easier to explain to the public and easier to check. The project also shows how to test such a tool fairly before anyone uses it.

This is a learning project, not an official tool.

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

### The main lesson

Each source helped with a different part of the project, but one lesson matters most: the past cannot tell us exactly what will happen next. A place with many collisions this year can have fewer next year, because the numbers also change by chance [4]. The past is still a useful clue. So we use several years, give a range and not only one number, and test every method on a year that it has not seen.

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

## 3. Data

We used six sources. All of them are open data, so anyone can download them and check our work. The [data dictionary](data_dictionary.md) explains every table and column.

| Data | What it gives us | Size | Source |
|---|---|---|---|
| Collisions (STATS19) | Where, when and how serious | 2,389 collisions, 2021 to 2025 | Department for Transport |
| Traffic | Average motor vehicles per day | 106 places on the roads | Department for Transport |
| Roads | Length and type of each road | About 2,000 km | Ordnance Survey |
| Weather | Rain in each hour | 43,823 hours | Open-Meteo |
| City boundary | Which places are in Edinburgh | One boundary | Office for National Statistics |
| Deprivation ranks | A check of the errors in more and less deprived areas | 597 small areas | Scottish Government |

### The collisions

Each row is one collision in which at least one person was hurt. Of the 2,389 collisions, 28 were fatal, 721 were serious and 1,640 were slight. The yearly number did not change much: the lowest was 450 in 2023, and the highest was 506 in 2022.

We start in 2021 for a reason. Edinburgh introduced most of its 20 mph limits from 2016 to 2018, and the police changed how they record injuries in 2019 [1]. Our data starts after both changes. But 2021 was still not a normal year, because of Covid. Traffic on the main roads grew by about 16% from 2021 to 2025.

### How we joined the data

We did all the map work (GIS) in Python with GeoPandas: cutting the roads at the city boundary, measuring their length, and putting each collision in a square.

We divided the city into squares of 500 m and kept the 975 squares that contain a road. Each collision belongs to the square where it happened. Three collisions are just outside the edge of our road map, so the squares hold 2,386 collisions. In 485 squares, no collision was recorded.

Each piece of main road takes its traffic from the nearest count place on the same road. The weather data uses GMT, but the collision times use UK clock time. We changed the collision times to GMT before we joined them.

### New data for one extra test

In November 2026, the Department for Transport published the first collisions of 2026. These numbers are provisional, so they may change. We used only January to June, with 239 collisions in Edinburgh, because the later months are not complete. We kept this data for one extra test and never used it to build a model.

### Problems in the data

- **Some collisions are missing.** The data has only injury collisions that the police know about. A place with no records is not always safe.
- **Small streets have almost no traffic data.** Only 10 of the 106 count places are on minor roads. If a small street has many collisions, we cannot say if it is dangerous or just busy.
- **Many traffic numbers are estimates.** Only 145 of the 493 yearly figures come from a count in that year.
- **The weather is the same for the whole city.** It is also an estimate. When the police recorded rain, the weather data agreed in 184 of 260 collisions (71%).
- **The road map is newer than the collisions.** It is from October 2026, so a road that was changed after a collision could be wrong for that year.

The data has no names, and we do not use age, sex or deprivation to predict. Section 8 explains how we protect people.

## 4. Method

Every method had to answer the same question: if a team can check only 10% of Edinburgh's roads, which places should it choose, and how many of next year's collisions will happen there?

### The squares

We ranked the 500 m squares from section 3. We kept the squares with no recorded collision, because a collision could still happen there later.

We also tried 250 m and 1 km. The small squares found 48% of the collisions when we chose and scored them with the same years, but only 36% in a new year. With 500 m squares, the two numbers were 36% and 34%. The small squares still found slightly more in the new year, but most of their advantage disappeared. We kept 500 m because its result was more stable.

### The score

Each method ranks the 975 squares. We take the highest squares until they hold 10% of the road length. We call them the top squares, or hotspots. The score is the share of the next year's collisions that happen inside them. Choosing roads by chance would find about 10%.

We use road length and not the number of squares, because some squares have much more road than others [3].

### The methods

| Method | How it works |
|---|---|
| Last year | Collisions in the square last year |
| **Average of past years** | Average collisions per year in the square. This is our main simple method |
| Adjusted average | The average, moved towards what is normal for that length of road. The idea comes from [4] |
| Count regression | A statistical model for counts (Poisson regression) |
| Random forest | The average answer of many decision trees |
| Gradient boosting | Many small trees, where each new tree corrects the errors of the earlier ones |

The last three are the models. They use seven clues for each square: road length, main road length, number of junctions, main road traffic, last year's collisions, the past average, and the past average of the squares around it. All the collision and traffic clues come from earlier years only. A model must not see the year that it predicts.

### Why these three models

We chose three common models, from simple to more complex. The count regression is made for counts like ours, and it is the easiest to explain. Random forest and gradient boosting can find more complicated patterns, and they had smaller errors than two standard count models in the study from Tennessee [8].

We did not use deep learning. For the final test, the models learn from only three years of data (2,925 rows), and in each year about three quarters of the squares have no collision. A very large model could learn chance instead of real patterns, and it would be harder to explain. We also did not try a full Bayesian model like the one in [4]. We tested only a simpler version of that idea, the adjusted average.

### The tests

| Test | The models learn from | They predict | Why |
|---|---|---|---|
| New year | The years before | 2023 and 2024 | To compare the models and choose their settings |
| Hidden places | The years before, without the hidden area | 2023 and 2024 | To see if they work in places that they do not know [9] |
| Final test | 2022 to 2024 | 2025 | To test the chosen model once |
| Extra test | 2022 to 2025 | January to June 2026 | To test again on completely new data |

The year 2021 is used only as past data, because we have no earlier year to predict it from. For the hidden places, we cut the city into 29 blocks of 4 km. We chose 4 km because nearby squares had similar collision numbers up to about that distance.

We chose the count regression before we looked at any model result for 2025. One thing was not perfect: we had already scored the simple average on 2025 in an earlier step. This is one reason why we added the extra test. We saved its rules before we ran it.

### How sure we are

With other collisions by chance, each score would be a little different. To measure this, we made 2,000 random copies of the list of squares. In each copy, some squares appear more than once and others do not appear. We scored every copy, and the middle 95% of the scores is the range that we report.

We also set a rule before the final test: if the range of the difference between the model and the average includes 0, the model is not clearly better, and we recommend the simple average.

For one square, we give a likely range for the next year. It uses the past collisions and the road length of the square, and it is made to be right 90% of the time.

### Four more checks

- **Main roads only.** We compared the squares with a rule that needs no collision data: look at all motorways and A roads, which are 9.9% of the road length. A collision counts if it is closer to a main road than to any other road. We added this check after the final test, so it was not part of the first plan.
- **Rain.** We compared all wet and dry hours, including the hours with no collision. The model allows for the hour, weekday, month and year, because collisions and rain both change with time.
- **Fairness.** We compared the predictions with the real numbers in five groups of areas, from the most to the least deprived. We never used deprivation to predict.
- **Signs of lost control.** Our data does not record risky driving, but it does record if a vehicle skidded, turned over, left the road or hit something beside it. We compared when and where these signs were more common. A count regression compared each condition with the other four equal. We looked at the data once before we fixed the rules, so this is an exploration and not a test.

## 5. Results

After each main result, we say what it shows and what it cannot show.

### Collisions are concentrated in a few places

![Map of recorded injury collisions in Edinburgh by 500 m square](../05_results/figures/hotspot_map_500m.png)

*Figure 1. Recorded injury collisions in each 500 m square, 2021 to 2025.*

The 46 highest squares hold 10% of the road length and 36% of the collisions from 2021 to 2025. Ten of the 13 highest squares are in or near the city centre. The other three are by the City Bypass, on St John's Road and near Crewe Toll.

**This shows** where the police recorded the most collisions. **This cannot show** where a journey is most dangerous, because busy places have more collisions.

### Hotspots are partly real and partly chance

About 40% of one year's hotspots were hotspots again in the next year. If hotspots were only chance, this would be about 5%. So part of the pattern is real.

But the same places also had fewer collisions one year later. The hotspots of 2021 had 213 collisions in 2021 and 150 in 2022. This is the effect that we described in section 2: a very bad year is usually followed by a more normal one. If a team repairs a road after its worst year, the numbers may fall even if the repair did nothing.

### The model did not beat the simple average

We first compared three models with the average on 2023 and 2024. The scores were close. In 2024, for example, the average found 33.5% and each model found 32.4%. The adjusted average was not clearly better either: it found 28.8% in 2023 and 30.1% in 2024, against 28.3% and 33.5% for the simple average. In places that they had not seen, random forest and gradient boosting lost much of their score, but the count regression did not. For example, random forest fell from 32.4% to 24.7% in 2024, and the count regression stayed at 32.4%. So we chose the count regression for the final test.

| Final test on 2025 | Collisions found | Share | 95% range |
|---|---|---|---|
| Last year's count | 145 of 469 | 30.9% | 22.1% to 40.3% |
| **Average of past years** | 160 of 469 | 34.1% | 24.9% to 43.2% |
| Count regression | 160 of 469 | 34.1% | 25.3% to 43.0% |
| Model minus average | 0 | 0.0 points | -4.1 to 3.7 points |

The range of the difference includes 0. By the rule that we set before the test, the model is not clearly better, and we recommend the average.

**This shows** that road and traffic data added no clear value to past collisions. **This cannot show** that machine learning never helps. The test has only 469 collisions, so a model could be about 4 points better or worse and we could not prove it.

### Main roads alone find more than both

| Rule | 2023 | 2024 | 2025 |
|---|---|---|---|
| Top squares, ranked by the average | 28.3% | 33.5% | 34.1% |
| **All motorways and A roads** | **44.0%** | **42.8%** | **42.1%** |

Both rules cover about 10% of the road length, but the main roads hold more collisions in every year. The reason is probably that each square mixes main roads with quiet streets, so part of the 10% is used on quiet streets.

**This shows** that whole squares are not the best way to choose 10% of the roads. **This cannot show** that main roads are more dangerous for each journey, because they carry much more traffic. It also does not tell a team which main road to visit first.

### New data gives the same answers

| January to June 2026 | Collisions found | Share | 95% range |
|---|---|---|---|
| Average of past years | 70 of 239 | 29.3% | 21.0% to 37.7% |
| Count regression | 63 of 239 | 26.4% | 18.1% to 34.4% |
| Model minus average | -7 | -2.9 points | -7.4 to 1.1 points |
| All motorways and A roads | 95 of 239 | 39.7% | |

Again, the range of the difference includes 0, and the main roads found more than both. This test is small and the numbers are provisional, so it supports the final test but does not replace it.

### What the model relies on, and where it is wrong

The model relies mostly on past collisions. When we mixed up all the clues about past collisions, it lost 21.0 of its 34.1 points. When we mixed up all the road clues, it lost 3.9 points. This may explain why the model and the average are so close: both use mostly the same information.

The model is too low in the busiest squares. In its top eight squares it predicted 4.3 collisions on average, and the real average was 6.5. Quiet squares are not always safe. The 512 squares with no collision from 2021 to 2024 had 31 collisions in 2025.

One number for one square is also uncertain. The highest square had 8.5 collisions a year on average. Its likely range for 2025 was 3 to 13, and the real number was 3. We tested these ranges on 2023, 2024 and 2025. The real number was inside the range for about 98% of all squares, and for 94% to 96% of the 50 busiest squares.

### Is the result fair to different areas?

| Type of area | Real collisions | Average | Model | Found in the top squares |
|---|---|---|---|---|
| 1 (most deprived) | 113 | 122 | 102 | 16% |
| 2 | 166 | 185 | 140 | 34% |
| 3 | 339 | 337 | 280 | 53% |
| 4 | 267 | 283 | 290 | 38% |
| 5 (least deprived) | 427 | 440 | 467 | 17% |
| No postcodes, such as parks | 86 | 85 | 199 | 26% |

*The numbers add up 2023, 2024 and 2025. The top squares are ranked by the average.*

The average is close to the real number in every group. The model is 16% too low in groups 1 to 3 together. This is one more reason to prefer the average.

But the top squares miss most collisions in the most deprived areas and also in the least deprived areas, because many top squares are near the city centre. If a team uses only this list, those areas get less help. **This cannot show** why the groups differ. Group 1 has only 50 squares, so its numbers could change by chance.

### When collisions happen, and who is hurt

- **Time.** About 27% of the collisions (647 of 2,389) happened from 4 to 7 pm. The roads may also be busier then, so this does not prove that driving is riskier.
- **Month.** August had the most collisions (246 in five years) and January had the fewest (169). January is probably low partly because of the Covid lockdown in 2021. We do not know why August is high. Visitors and festivals are one possible reason, but we have no data about them.
- **People walking.** They were 21% of all people hurt (608 of 2,946), but 32% of the people killed or seriously injured (248 of 781).
- **Rain.** We found no clear effect. Wet hours had 9% more collisions than dry hours, but it rains more often during the day, when there are also more collisions. After we allowed for time, the difference was gone (ratio 0.99, 95% range 0.90 to 1.09). A ratio of 1 means no difference. The weather data is one estimate for the whole city, so it could hide a small effect.

The [findings summary](findings_summary.md), the [model results](model_results.md) and the [model card](model_card.md) give more detail.

### When drivers lost control

Of the 2,334 collisions with a motor vehicle, 409 (18%) had a sign that a driver lost control.

| Condition | With signs | Without the condition | Times as common (95% range) |
|---|---|---|---|
| Speed limit of 40 mph or more | 29.7% | 14.7% | 1.82 (1.50 to 2.20) |
| Midnight to 6 am | 33.3% | 16.9% | 1.72 (1.25 to 2.37) |
| Wet or icy road | 24.2% | 15.3% | 1.45 (1.21 to 1.75) |
| Away from junctions | 21.2% | 14.6% | 1.21 (1.01 to 1.46) |
| Saturday or Sunday | 19.8% | 16.8% | 1.13 (0.93 to 1.38) |

*The last column compares collisions that are the same in the other four conditions. A value of 1 means no difference.*

**This shows** that signs of lost control were more common on faster roads, on wet or icy roads and late at night. The weekend difference is not clear, because its range includes 1. **This cannot show** that a driver took a risk. Ice, a fault in the vehicle or another driver can also be the cause. The night result is based on only 84 collisions. The [note on lost control](driving_signs.md) gives the rules and more detail.

## 6. Dashboard

We built a small dashboard for a road safety analyst at a council. This person knows Edinburgh but is not a data specialist. The dashboard helps with one decision: "We have time to visit a few places this month. Which places should we look at first?"

![The first page of the dashboard, with the machine learning list on a map and the reasons for one square](../03_dashboard/assets/dashboard.png)

*Figure 2. The first page of the dashboard, with the machine learning list and the reasons for one square.*

The dashboard says "crash" and not "collision", because it is a simpler word. It has three pages:

- **Where to look first:** a map and two lists. People can switch between the simple average, which we recommend, and the machine learning model. People choose a square with a click on the map, or with a street name in the search box. Then they see its recorded collisions, the likely range for 2026 and the traffic on its main roads. For the model, it also shows how much each reason changes the model's number, such as past collisions here and in the squares around it.
- **When crashes happen:** the hours, days and months with the most collisions.
- **How to read this:** what the numbers mean, how good they are, and what they cannot tell us.

The two lists are similar. The average chooses 46 places and the model chooses 45, and 38 places are on both lists.

The results changed the design in five ways:

| What we found | What the dashboard does |
|---|---|
| The model did not beat the average | It shows the average first, and each list has its test result beside it |
| The model was too low in the busiest squares | It tells people to use the likely range, not the model's number |
| One number for one square is uncertain | It shows a range, such as "3 to 12" |
| Main roads alone found more | It tells people to start with the main road in a square |
| A busy place is not always a dangerous place | It shows the traffic beside the collisions, and says when we do not know it |

### Our own check of the design

Before the user test, we looked at the pages in the window sizes of a phone, a tablet and two laptops, and tried them with only a keyboard. We fixed five problems. The biggest one was that a place opened only with a click on a square of about 12 pixels, so we added the search box, which also works with only a keyboard. We also made the first page shorter, stopped numbers from being cut on a tablet, made weak text and borders darker, and added descriptions for screen readers.

A standard accessibility tool found two kinds of problems on each page before these changes, and none after them. The only motion is a black border that moves to the chosen square in 0.7 seconds, so that people can find it. The [design notes](../03_dashboard/DESIGN.md) have the full list.

### User test

Two or three people will try three tasks without help: find one place to visit first, say how many collisions it could have in 2026, and give one reason to be careful with that number. **This test has not been done yet.** The [test plan](../03_dashboard/USER_TEST.md) is ready, and the results will be added here.

## 7. What the results mean, and their limits

### What a road safety team could do

1. **Start with a simple list.** The average of past years is easy to calculate and easy to explain, and our model was not clearly better.
2. **Look at the main roads first.** They have about 10% of the road length, and they had 42% of the collisions in 2025. A team can start with the main roads inside the top squares.
3. **Use several years, not one.** One bad year can be chance.
4. **Look outside the list too.** About two thirds of the collisions in 2025 happened outside the top squares.
5. **Visit the place.** The data shows where collisions happened, but not why.

### The limits

- **Counts are not risk.** We do not know how many people walk or cycle in each place, and we know the traffic only on main roads. So we cannot say how dangerous one journey is.
- **Only recorded collisions.** Places where people do not report collisions can look safer than they are.
- **Small numbers.** With 469 collisions in 2025, the ranges are wide. A small advantage of the model could be hidden.
- **2025 was not completely new.** We had scored the simple average on 2025 before we built the models. The extra test on 2026 helps with this problem, but it is small.
- **Our choices change the list.** With 250 m or 1 km squares, only 51% to 59% of the hotspot area stayed the same. A list with 5% or 20% of the road length would also be different.
- **The main roads rule came late.** We added it after the final test. It worked again on the 2026 data, but it needs a proper study.
- **Little data about driving.** We studied signs of lost control, but our data does not record speeding, phone use or alcohol. So we cannot say why a driver lost control.
- **One city and five years.** We did not test the methods in any other city.

## 8. Ethics

This project is about places, not people. But a map can still hurt people if someone uses it in the wrong way. We wrote an [ethics note](ethics_note.md) that follows the headings of Police Scotland's draft framework [10]. These are the main risks and what we did:

| What could go wrong | Who could be harmed | What we did |
|---|---|---|
| Police patrol only the places on the map, record more there, and the map sends them back [5] | Communities that are patrolled more | We say clearly that it is not for patrols |
| A place with few records looks safe | Cyclists especially, because fewer of their injuries can be linked to police records [2] | We warn that "no records" does not mean "safe" |
| Someone recognises one person's collision | People in collisions and their families | The dashboard and the maps show "fewer than 3" for very small numbers |
| Help goes mostly to the city centre | People in the most deprived areas, and in other areas outside the centre | We report this result, and say that this must not be the only list |
| A neighbourhood gets a bad name | Residents and businesses | We name streets, not neighbourhoods |
| People trust one number too much | All road users | We show ranges and past errors |

We did not use age, sex or deprivation to predict. We used deprivation only to check the errors. A person must always make the final decision.

## 9. Conclusion

We wanted to know if road, traffic and past collision data can predict next year's collision places better than a simple ranking.

**The answer is: not clearly.** Past data does help. The top squares hold only 10% of the road length, but they had 34.1% of the collisions in 2025. But our model and the simple average of past years found the same number: 160 of 469.

So a road safety team should use the simple method. It is easy to read, easy to use and easy to explain, and the more complex method did not clearly find more. The team should look first at the main roads, because they had 42.1% of the 2025 collisions in about 10% of the road length. This does not mean that main roads are more dangerous for each journey. They also carry much more traffic.

This matters beyond Edinburgh. Before a team pays for a complex tool, it should compare the tool with a simple method, on data that neither has seen.

### What should come next

1. Test the dashboard with people.
2. Rank pieces of main road, not whole squares.
3. Add more years, and try a Bayesian model like the one in [4].
4. Test again on the full data for 2026, when it is published.
5. Find data about how many people walk and cycle, to study risk and not only counts.
6. Ask the Department for Transport for the police's opinion on what caused each collision. It is not in the open files, and it would help to study risky driving.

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

## Data credits

- Contains public sector information licensed under the Open Government Licence v3.0.
- Source: Office for National Statistics licensed under the Open Government Licence v.3.0.
- Contains OS data © Crown copyright and database right 2026.
- Contains Royal Mail data © Royal Mail copyright and database right 2026.
- [Weather data by Open-Meteo.com](https://open-meteo.com/). Contains Copernicus Climate Change Service information.

## Appendix: which code made each number

All the scripts are in `src/`. The tables are in `05_results/tables/`. "Shown" means that the script shows the number on the screen.

| Section | Numbers | Script | Table |
|---|---|---|---|
| 3 and 5 | Collisions by year and month, time of day, people hurt | [Notebook](../02_notebooks/01_understanding_collision_data.ipynb) | In the notebook |
| 3 | Road length, squares, squares with no collision | `data/build_roads.py`, `data/build_squares.py` | Shown |
| 3 | Traffic count places and estimates | `data/build_traffic.py` | Shown |
| 3 and 4 | Collisions by severity, traffic growth, rain in both sources, squares with no collision in one year, similarity of nearby squares | `data/check_report_numbers.py` | Shown |
| 4 and 7 | Square sizes | `visualization/compare_sizes.py` | `square_sizes.csv` |
| 4 | Number of 4 km blocks, scores in hidden places | `models/check_places.py` | `hidden_places.csv` |
| 5 | Map and number of top squares | `visualization/map_hotspots.py` | Figure 1 |
| 5 | Share of collisions in the top squares, 2021 to 2025 | `visualization/compare_sizes.py` | `square_sizes.csv` |
| 5 | Hotspots in the next year | `visualization/check_next_year.py` | `next_year.csv` |
| 5 | Scores for 2023 and 2024 | `models/baselines.py`, `models/train_models.py` | `baselines.csv`, `model_check.csv` |
| 5 | Final test on 2025 | `models/final_test.py` | `final_test.csv` |
| 5 | Main roads | `models/check_main_roads.py` | `main_roads_check.csv` |
| 5 | Extra test on 2026 | `models/extra_test.py` | `extra_test.csv` |
| 5 | What the model relies on | `models/explain_model.py` | `clue_importance.csv` |
| 5 | Busiest and quiet squares | `models/study_errors.py` | `errors_by_group.csv` |
| 5 | Likely range of one square | `models/likely_range.py` | `range_check.csv` |
| 5 | Types of area | `models/check_fairness.py` | `fairness_check.csv` |
| 5 | Rain | `models/weather_model.py` | `weather_effect.csv` |
| 5 | Signs of lost control | `models/driving_signs.py` | `driving_signs.csv` |
| 6 | Numbers in the dashboard | `features/build_dashboard.py`, `features/build_times.py` | `dashboard_squares.csv`, `dashboard_times.csv` |
| 6 | The model's list and its reasons | `models/predict_next_year.py` | `dashboard_model.csv` |
