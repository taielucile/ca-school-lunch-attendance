# California school meals and attendance

**Attendance denominator analysis for [Feed California Kinders](https://github.com/whippedfruit/Feed-California-Kinders)**

Taiel Lucile maintains this analysis repository. The Feed California Kinders link above leads to the team's shared project repository.

This repository documents school-level attendance denominator estimates for transitional kindergarten (TK) and kindergarten (K) in California. It combines California Department of Education (CDE) enrollment and absenteeism records with district attendance and meal data to assess what can be measured, estimated, and compared across sources.

## Start here for new collaborators

Feed California Kinders studies how schools provide meals to students on half-day schedules, with a focus on transitional kindergarten (TK) and kindergarten (K).

1. Read the [project overview](docs/START_HERE.md) for the research question and how we estimate attendance.
2. Open the [Lodi K–5 study](studies/lodi_2025_26/README.md) for a district example with final report figures and R reproduction instructions. The figures use modeled attendance. The next check is whether comparable district attendance records change the school-level patterns.
3. Read the [statewide matching review](docs/fns10_pubschls_2026_11_04_comparison.md) before working with the [candidate matches](results/2024_25/fns10_pubschls_2026_11_04_all_candidates_review_only.csv) or [manual review ledger](results/2024_25/fns10_sponsor_manual_review_ledger_2026_11_04.csv).

### First statewide work session

The immediate task is to see how well 2024–25 meal-claim sites can be linked to schools in the California Department of Education directory. Start with the existing exact-name baseline. Then compare a fuzzy name match across the full directory with a pass that restricts candidates to the corresponding district where that relationship is known. Review ambiguous names and cases where a meal sponsor serves schools outside its own district. Track confirmed links, unresolved candidates, and rejected matches so the team can reproduce the decisions.

A school match identifies where meal claims may belong. The statewide claims aggregate meals across grades. The [source guide](data/README.md) describes the inputs and reproduction steps. The [research status](docs/current_status.md) records open measurement questions.

## Research scope

School meal participation analyses depend on denominators aligned with the same schools, grades, and reporting periods as meal records. Statewide public CDE files report Census Day enrollment and combined TK/K absences, but not duration-weighted annual attended days by school and grade. The analyses therefore construct attendance proxies, assess their coverage, and compare them with district-reported attendance where compatible records are available.

## Research files

| Resource | Contents |
| --- | --- |
| [Project overview](docs/START_HERE.md) | Research scope, analytical approach, and Ventura example |
| [Results](results/README.md) | Statewide and district estimates, validation files, and meal-source reviews |
| [Research status](docs/current_status.md) | Source-checked findings, corrections, and unresolved questions |
| [Lodi 2025–26 meal analyses](studies/lodi_2025_26/README.md) | K–5 results and figures, the earlier kindergarten handoff, R reproduction, and source QA |
| [2025–26 variable guide](docs/reading_2025_26_files.md) | File structure, fields, and missingness |
| [Denominator methods](docs/denominator_method_note.md) | Measurement assumptions and sensitivity specifications |
| [Calculation map](docs/repository_workflow.md) | Links between source files, scripts, checks, and outputs |
| [Documentation index](docs/README.md) | District analyses, source audits, and earlier work |
| [Source files and reproduction](data/README.md) | Input versions and commands |

## Main 2025–26 attendance estimate

```text
Estimated TK/K average daily attendance
    = TK/K Census Day enrollment − (combined TK/K days absent / 180)
```

The 180-day term is an assumed school-year benchmark; Census enrollment does not account for individual enrollment duration. Alternative specifications use cumulative enrollment or allocate grouped absences to grades. The [method note](docs/denominator_method_note.md) describes these choices and their limitations.

## Source-checked findings

The statewide attendance and Ventura figures below come from the October 31, 2026 source review. The Lodi and meal-linkage entries incorporate the November follow-ups.

- **Statewide:** 6,165 non-placeholder school records had positive TK/K Census enrollment; 5,912 supported the combined attendance estimate.
- **Ventura:** [17 matched schools](results/2025_26/ventura_17_school_ada_validation.csv) have district-reported TK/K average daily attendance for comparison with the Census- and cumulative-based estimates.
- **Lodi:** Across 31 matched schools, the district workbook records 70,667 kindergarten breakfasts and 203,639 lunches. The [Lodi handoff](studies/lodi_2025_26/README.md) compares these counts with modeled kindergarten attendance days. The workbook's meal service dates remain unverified.
- **Statewide meal claims:** The [2024–25 FNS10 review](results/README.md#202425-statewide-meal-claims) uses the November 4 CDE directory and a manual review ledger to evaluate possible meal-site-to-school links. Statewide claims cover meals across grades.

See [research status](docs/current_status.md) and the [October 31 source audit](docs/independent_research_integrity_audit_2026_10_31.md) for corrections and evidentiary scope.

## Code and outputs

| Location | Contents |
| --- | --- |
| [`results/`](results/README.md) | Committed derived CSV and JSON files |
| [`scripts/`](scripts/) | 2025–26 extraction, verification, and matching scripts |
| [`R/`](R/) and [`RUN_ALL.R`](RUN_ALL.R) | Earlier 2024–25 analysis |
| [`tests/`](tests/) | Integrity and regression checks |
| [`data/`](data/README.md) | Source inventory and required input filenames |
| [`docs/`](docs/README.md) | Methods, district notes, audits, and historical decisions |

Original CDE and district inputs are managed separately. Committed `results/` files and new local `output/` runs should be compared using the documented source versions and processing steps.

The [research archive](docs/archive/README.md) contains superseded handoffs, earlier memos, and the previous README.
