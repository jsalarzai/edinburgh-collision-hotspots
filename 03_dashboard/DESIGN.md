# Dashboard design

**Status:** December 2026. The three pages are built. The next step is the [user test](USER_TEST.md).

## Who is it for?

A road safety analyst at a council. They know Edinburgh, but they are not a data specialist.

## What decision does it help with?

"We have time to visit a few places this month. Which places should we look at first?"

The dashboard gives a starting list. A person checks each place and makes the decision.

## Pages

| Page | What it answers |
|---|---|
| Where to look first | Which places should we look at first, what is the likely range for next year, and why did the model choose a place? |
| When crashes happen | Which hours, days and months have the most crashes? |
| How to read this | What do the numbers mean, and what can they not tell us? |

## Rules

- Show two lists: the simple average first, and machine learning second, because the model did not beat the average.
- Show the test result beside each list, so that people know how good it is.
- When people choose the machine learning list, show the reasons for each place. Say that they explain the model, not why crashes happen.
- Show the likely range beside every prediction, never one exact number alone.
- Show traffic beside the count, and say when it is not known.
- Write "fewer than 3" for very small numbers, so that no single person's crash can be seen.
- Name streets, not neighbourhoods.
- Always show this warning, in the side menu: "Recorded crashes only. Some are missing."
- Never use the dashboard to decide where police patrol, or to say that a place is safe.

## How we will test it

Two or three people will try these tasks without help:

1. Find one place to look at first.
2. Say how many crashes it could have next year.
3. Say one reason to be careful with that number.
