# When do collisions show signs that a driver lost control?

**Status:** first version, December 2026. The code is in `src/models/driving_signs.py` and the numbers are in `05_results/tables/driving_signs.csv`.

## In short

Open data does not record risky driving, such as speeding or using a phone. It does record signs that a driver lost control. In Edinburgh from 2021 to 2025, 409 of 2,334 collisions with a motor vehicle (18%) had one of these signs. They were more common on faster roads, on wet or icy roads, and from midnight to 6 am.

## The rules

A collision has a sign of lost control if a car, taxi, van, lorry, bus or motorcycle did at least one of these things:

1. It skidded or turned over.
2. It left the road.
3. It hit something beside the road, such as a wall or a lamp post.

Bicycles do not count. "Unknown" codes do not count as a sign.

We looked at the data once before we fixed these rules. So this is an exploration, not a final test.

## The result

| Condition | Collisions | With signs | Without the condition | Times as common (95% range) |
|---|---|---|---|---|
| Speed limit of 40 mph or more | 428 | 29.7% | 14.7% | 1.82 (1.50 to 2.20) |
| Midnight to 6 am | 84 | 33.3% | 16.9% | 1.72 (1.25 to 2.37) |
| Wet or icy road | 553 | 24.2% | 15.3% | 1.45 (1.21 to 1.75) |
| Away from junctions | 1,007 | 21.2% | 14.6% | 1.21 (1.01 to 1.46) |
| Saturday or Sunday | 520 | 19.8% | 16.8% | 1.13 (0.93 to 1.38) |

The last column compares collisions that are the same in the other four conditions. A value of 1 means no difference. The table uses the 2,288 collisions with all the details.

**This shows** that signs of lost control were more common on faster roads, on wet or icy roads and late at night. The first three results stay almost the same without motorcycles, which can fall over because another vehicle hit them. The weekend difference is not clear, because its range includes 1.

## What this cannot show

- **It does not prove risky driving.** Ice, a fault in the vehicle or another driver can also make a vehicle skid.
- **It does not show how often people lose control.** We only see collisions with an injury, not all journeys.
- **The night result is based on only 84 collisions.** It changes a lot from year to year.
- **It must not be used to judge a person.** We did not use the age or sex of drivers.

## What could come next

The police also record what they think caused a collision. This is not in the open files, but researchers can [ask the Department for Transport for it](https://www.gov.uk/government/statistical-data-sets/road-safety-open-data).
