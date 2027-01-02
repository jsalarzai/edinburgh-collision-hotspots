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
- Always show this warning in the side menu: "Recorded crashes only. Some are missing." A phone hides the side menu, so each page also says it in one line.
- Let people choose a place in two ways: a click on the map, or a street name in the search box. The search box also works with only a keyboard.
- Motion must help people. Only the black border of the chosen place moves, for less than a second, and the map stays still.
- Give the map, the charts and the tables a description for screen readers.
- Never use the dashboard to decide where police patrol, or to say that a place is safe.

## What we fixed before the test with people

We looked at the pages in the window sizes of a phone, a tablet and two laptops, and tried them with only a keyboard. We found five problems:

| Problem | What we changed |
|---|---|
| A place opened only with a click on a square of about 12 pixels. With only a keyboard, it was impossible | A search box for street names, and a black border around the chosen square |
| On a small laptop, more than a third of the map was below the screen | A smaller title and shorter text |
| On a tablet, some numbers were cut. On a phone, the warning was hidden in the side menu | The numbers move below each other, and each page has one line of the warning |
| Small grey text and the orange borders were hard to see, and the red switch looked like an alarm | Darker text, a darker border with a white line, and the blue of the map as the main colour |
| Screen readers got no description of the map and the charts | A short description for the map, each chart and each table |

We also checked the pages with [axe](https://github.com/dequelabs/axe-core), a standard tool for accessibility. Before the changes, it found two kinds of problems on each page: weak contrast and a missing heading level. After the changes, it found none. No tool can find every problem, so the test with people is still needed.

When the dashboard was online, tests on a real phone and a tablet found three more problems:

- A click on the "+" or "-" button of the map also chose the square behind the button. A short script now stops the click before it reaches the map.
- After a click, the map became pale for a moment, and the black border moved slowly to the new place. The map now loads less data, does not wait for a second click, and moves the border in 0.2 seconds. In a test with a slow phone and a slow connection, this takes about 1 second and not 2.
- On a phone and a tablet, people had to swipe sideways to read the list of places. The list now puts long street names on two lines. A phone shows four of the six columns, and the details of each place show the other two.

**One limit:** the search box knows only the one or two street names that each square has. For other streets, people must use the map.

## How we will test it

Two or three people will try these tasks without help:

1. Find one place to look at first.
2. Say how many crashes it could have next year.
3. Say one reason to be careful with that number.
