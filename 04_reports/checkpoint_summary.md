# Where will Edinburgh's road collisions concentrate next year?

**A two-page summary, December 2026. Updated after the machine learning test**

## In short

Road collisions in Edinburgh are concentrated in a small part of the city. A simple method, ranking places by their average number of past collisions, found 34% of the 2025 collisions by looking at only 10% of the road length. A machine learning model with road and traffic data found exactly the same share. So the simple method is the better choice, because it is easier to explain.

## The question

Road safety teams cannot visit every street, so they must choose where to look first. The usual way is to rank places by past collisions. But one bad year can be chance, and a high count may only mean a busy road.

**Can road, traffic and past collision data predict where collisions will concentrate next year better than ranking places by past counts?**

The answer is no: we found no clear improvement.

## The data

| Data | Source | Used for |
|---|---|---|
| 2,389 injury collisions, 2021 to 2025 | Department for Transport | Where and when collisions happened |
| 2,000 km of roads | OS Open Roads | Length of road in each place |
| 43,823 hours of weather | Open-Meteo (ERA5) | Rain in every hour, with and without collisions |

Traffic counts from the Department for Transport were also used, but only in the machine learning models and only for motorways and A roads, because small roads have almost no counts.

## The method

1. **Divide the city.** Edinburgh was divided into 500 m squares. All 975 squares that contain a road were kept, including the 485 with no recorded collision, because a collision could happen there in the future.
2. **Rank the squares** using past years only.
3. **Check the next year.** Starting from the highest square, squares were chosen until they held 10% of the road length. Then the next year's collisions inside them were counted.

The last step works like an exam with new questions. A method that is tested on the same collisions it learned from looks better than it really is.

## The results

![Map of recorded injury collisions in Edinburgh by 500 m square](../05_results/figures/hotspot_map_500m.png)

**1. Collisions are concentrated.** The 46 highest squares hold 10% of the road length and 36% of the collisions from 2021 to 2025. The highest squares are mostly in or near the city centre, with others near Crewe Toll, on St John's Road and by the City Bypass.

**2. Hotspots are partly real and partly chance.** About 40% of one year's hotspots were still hotspots the next year. If it were only chance, this would be about 5%. But the same places also had fewer collisions the next year: 213 in 2021, then 150 in 2022. This is called regression to the mean, and it can make a road safety measure look better than it is.

**3. The average of past years is a strong simple method.**

| How squares were ranked | 2023 | 2024 | 2025 |
|---|---|---|---|
| Last year's count | 25.2% | 26.6% | 30.9% |
| **Average of past years** | **28.3%** | **33.5%** | **34.1%** |
| Average, adjusted for chance | 28.8% | 30.1% | 34.3% |

*Share of each year's collisions found in 10% of the road length. Choosing roads by chance would find about 10%.*

**4. Machine learning did not beat the average.** Three models were compared on 2023 and 2024. The best one, a count regression, was chosen before the 2025 result was opened. In the final test, the model and the average each found 160 of 469 collisions. The difference was 0 points, with a 95% range from -4.1 to 3.7. An extra test on January to June 2026 gave the same answer: the average found 70 of 239 collisions, and the model found 63.

**5. No clear effect of rain was found.** Wet hours had about 9% more collisions than dry hours. But afternoons have more collisions and also more wet hours. After allowing for hour, weekday, month and year, the difference was gone (ratio 0.99, 95% range 0.90 to 1.09).

## The limits

- **A count is not a risk.** The results are not adjusted for traffic. A square with many collisions may be busy and not dangerous.
- **Some collisions are missing.** Only injury collisions known to the police are included.
- **The numbers are small.** There were 469 collisions in 2025. The average found 160 of them and last year's count found 145, so the difference is only 15 collisions.
- **Most collisions are somewhere else.** Even the best simple method missed about two thirds of them.
- **A simpler rule finds more.** Motorways and A roads are also 10% of the road length, and they had 42% of the 2025 collisions. Each square mixes main roads with quiet streets, so ranking pieces of road could work better.
- **The size of the square matters.** With 250 m or 1 km squares, only 51% to 59% of the hotspot area stayed the same.
- **The weather data is one estimate for the whole city.** It could hide a small effect of rain.

## What comes next

A dashboard now shows counts, traffic and uncertainty together. The next step is to test it with two or three people. The details of the test are in the [model results](model_results.md). The [model card](model_card.md) explains what the model learned and where it is wrong.

This work is about places, not people. It should help a person decide where to look first. It must not be used to decide where police patrol, or to say that a place is safe.

---

*This is an independent educational project. It is not affiliated with the SAFER-AI project, Edinburgh Napier University or Police Scotland.*

*Contains public sector information licensed under the Open Government Licence v3.0. Contains OS data © Crown copyright and database right 2026. Weather data by Open-Meteo.com (CC BY 4.0), containing Copernicus Climate Change Service information. Full credits are in the [data dictionary](data_dictionary.md).*
