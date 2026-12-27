# Outline of the final report

**Status:** December 2026. This is the plan for the report, not the report.

**Title:** Can machine learning find Edinburgh's next collision hotspots better than a simple average?

**Reader:** a researcher or a road safety manager who has not seen the project.

**Length:** 8 to 12 pages, about 4,500 words with figures and tables.

## Sections

| Section | The question it answers | Words | Figure or table | Notes to use |
|---|---|---|---|---|
| Summary | What did we ask, do and find? | 200 | None | Write this last |
| 1. Introduction | What is the problem, and why Edinburgh? | 400 | None | README, project plan |
| 2. Background | What did other studies find, and what is missing? | 600 | None | [Literature review](literature_review.md) |
| 3. Data | What data did we use, and what are its problems? | 500 | Table of sources | [Data dictionary](data_dictionary.md) |
| 4. Method | What did we do, and why? | 800 | Table of the test design | [Literature review](literature_review.md), section 8 |
| 5. Results | What did we find? | 1,000 | Hotspot map, final test table, extra test table, main roads table, table of areas | [Findings](findings_summary.md), [model results](model_results.md), [model card](model_card.md) |
| 6. Dashboard | How can someone use the results? | 300 | Picture of the dashboard | [Design](../03_dashboard/DESIGN.md), [user test](../03_dashboard/USER_TEST.md) |
| 7. Discussion and limits | What do the results mean, and what can they not tell us? | 400 | None | "Limits" in each document |
| 8. Ethics | Who could be harmed, and what did we do about it? | 300 | None | [Ethics note](ethics_note.md) |
| 9. Conclusion | What is the answer, and what should come next? | 150 | None | All sections |
| References | Where can the reader check the sources? | | List of 10 sources | [Literature review](literature_review.md) |
| Appendix | Which code made each number? | | Table | `05_results/tables/` |

## Rules for the report

- Write "we found no clear improvement", not "the model failed".
- Give the total beside each percentage, such as "34.1% (160 of 469)".
- Give a range when there is one.
- After each main result, say what it shows and what it cannot show.
- Every number must come from a table in `05_results/tables/` or from the notebook.
