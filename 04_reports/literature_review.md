# Literature review: predicting road collision hotspots

**Status:** outline. Write this after finishing `reading_notes.md`.
**Length:** about two pages, or 800 to 1,000 words.

Compare sources in each section instead of describing them one at a time. Delete the prompts as you write.

## 1. The problem and why it matters

*Prompt: Why do road safety teams look for hotspots? What does the Edinburgh study add?*
*Sources: 1, 4*

## 2. What the collision data can and cannot show

*Prompt: Who is missing from police data? Why is a high count not the same as high risk?*
*Sources: 1, 2, 6*

## 3. Finding hotspots

*Prompt: How do density maps, squares and statistical models differ? Why can one bad year mislead?*
*Sources: 3, 4*

## 4. Predicting hotspots

*Prompt: Does machine learning clearly beat simpler models? How should predictions be tested?*
*Sources: 4, 8, 9*

## 5. Weather and time

*Prompt: What is known about rain and collisions, and why do cities differ?*
*Source: 7*

## 6. Using predictions in policing

*Prompt: How could a hotspot map create a feedback loop? What would Police Scotland's framework ask?*
*Sources: 5, 10*

## 7. The gap this project addresses

*Prompt: In two or three sentences, what has not been answered for Edinburgh, as far as your reading shows? Avoid claiming that nobody has done it.*

## 8. What this means for the method

Give each choice a reason and a source. If the reading does not support a choice, change the choice.

| Choice | Current plan | Reason | Source |
|---|---|---|---|
| Size of squares | 500 m, also tested at 250 m and 1 km | | |
| Baselines | Last year, average of past years, average pulled towards the city mean | | |
| Main measure | Share of next year's collisions in the top 10% of squares | | |
| Second measure | Prediction accuracy index | | |
| Test design | Train on earlier years, test on 2025 and on unseen areas | | |
| Traffic | Traffic flow combined with road length | | |
| Weather | Compare wet and dry hours, including hours with no collisions | | |

## References

*List every source you cite, with a link.*
