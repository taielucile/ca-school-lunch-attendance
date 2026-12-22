# California school meals and attendance

Welcome! This is Taiel Lucile's research workspace for the [Feed California Kinders project](https://github.com/whippedfruit/Feed-California-Kinders). Updated December 22, 2026.

We want to understand how school schedules affect young children's access to free breakfast and lunch. Our main focus is transitional kindergarten (TK) and kindergarten (K).

**Are you new to this project? You do not need to know statistics or GitHub to get started.**

| Read in this order | What you will find |
| --- | --- |
| **[1. Start here](docs/START_HERE.md)** | What the project is about and what we have learned so far |
| **[2. Find the data](docs/DATA_MAP.md)** | Where the files are, what they contain, and how to download them |
| **[3. Choose your first task](docs/CONTRIBUTOR_WORKPLAN.md)** | Three small ways you can help, with instructions |
| [4. Latest project status](docs/current_status.md) | More detailed findings and remaining questions |

## What have we done?

| Area | What we learned |
| --- | --- |
| California | We can estimate TK/K attendance for 5,912 schools with the available 2025–26 data. These are estimates, not actual attendance records. |
| Irvine | We have five days of meals and attendance by grade. We tested whether we could predict kindergarten meal rates from school totals. The first model did not work. [See the study](studies/irvine_grade_mixing/README.md). |
| Ventura | We compared our attendance estimates with actual district attendance for 17 schools. [See the comparison](results/2025_26/ventura_17_school_ada_validation.csv). |
| Lodi | We compared meal rates for kindergarten through fifth grade across 31 schools. Rates depend on how we estimate attendance. [See the study and figures](studies/lodi_2025_26/K5_MEAL_COMPARISONS.md). |
| School matching | California's meal records use site names, not always school IDs. We need to check which names belong to which schools. [See the review files](results/README.md#202425-statewide-meal-claims). |

We cannot yet calculate a reliable statewide kindergarten meal rate. The statewide meal files count meals for the whole school, not by grade. Some of our files are also from different school years.

## More resources

- [All results](results/README.md)
- [How our attendance estimates work](docs/denominator_method_note.md)
- [How to reproduce the work](data/README.md)
- [More detailed documentation](docs/README.md)
- [How to contribute](CONTRIBUTING.md)

The [shared project repository](https://github.com/whippedfruit/Feed-California-Kinders) contains the original data files. This repository contains analysis, results, and instructions.
