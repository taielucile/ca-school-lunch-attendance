# Irvine grade-mixing pilot
**Nov. 3–7, 2025 | 29 in-person schools**

**Bottom line.** First graders had a higher recorded lunch rate than PK and kindergarten combined at every school, but the school-level regression did not recover that difference. The estimated first-grade coefficient was lower than the younger-grade coefficient; the simple scatterplot also slopes downward rather than upward. This is a useful negative result for the proposed statewide identification strategy.

## A simple explanation

We know the number of lunches recorded for each grade in Irvine. First graders had more lunches per attended day than younger grades. Imagine we cover up the meal counts by grade and only show the total number of lunches for those grades at each school. Can a model use that total and the attendance of each grade to recover the original rates? We tried it. The model estimated the opposite ordering. That means the model needs more testing before we use it on schools where we do not already know the grade-level rates.

If you are new to statistics, begin with the direct validation table below. The rest of this document is the technical record for researchers who want to reproduce or improve the model.

## Data and construction
Source: [Feed-California-Kinders, Irvine directory](https://github.com/whippedfruit/Feed-California-Kinders/tree/ecf0e82fa37a2cc56aee8430416ab2256560c47c/Irvine), commit `ecf0e82fa37a2cc56aee8430416ab2256560c47c`. All five daily meal reports were parsed and their printed grand totals independently reconciled. Three attendance reports cover the same five weekdays. One observation is a school, not a school-day. Lunch counts are restricted to PK, kindergarten and first grade; divide the five-day sum by five for mean daily lunches and grade-specific ADA. The district labels transitional-kindergarten-age data "PK"; the equivalence of PK and TK should be confirmed before interpreting the results as strictly TK-specific. The kindergarten attendance PDF repeats 11.5 in its fourth column; the five-day average is invariant to this label issue. Sites were matched by exact name or four explicit variants documented in the script. The virtual academy has no matching meal records and is excluded.

All 29 in-person schools have complete K and first-grade lunch and attendance records. Twenty-eight have PK attendance; Vista Verde has neither PK attendance nor PK lunches. Stonegate and Woodbury have PK attendance but no PK lunch lines on any day. The primary model treats omitted rows as zero **recorded** lunches rather than claiming that no lunches were in fact eaten. Sensitivity models omit the two schools and then Vista Verde, and restrict the numerator and denominator to K and first grade only.

## 1. Requested results
The outcome is average daily recorded lunches across the selected grades. Coefficients are additional recorded lunches per additional average daily attendee, holding the other attendance variable constant. OLS includes an intercept; intervals and p-values use HC3 robust standard errors and a residual-degrees-of-freedom t reference.

| Term | Estimate | 95% CI | p |
|---|---:|---:|---:|
| Intercept | 10.528 | −8.636 to 29.693 | .269 |
| PK + K ADA (b1) | 0.746 | 0.342 to 1.151 | .001 |
| First-grade ADA (b2) | −0.171 | −0.665 to 0.322 | .482 |
| Contrast b2 − b1 | −0.918 | −1.785 to −0.051 | .039 |
| Scatterplot slope | −0.515 | −1.397 to 0.367 | .241 |

The scatterplot slope means that a ten-percentage-point larger first-grade attendance share corresponds to about **5.15 fewer recorded lunches per 100 attended student-days**, not more. The count regression has R²=.600; the scatter has R²=.054. A negative coefficient cannot be interpreted as a physically negative probability of taking lunch.

## 2. Direct validation
Because Irvine provides actual grade-specific lunch counts, we can evaluate what the aggregate regression should be trying to recover.

| Grade | Recorded lunches | Attended student-days | Lunches per 100 attended days |
|---|---:|---:|---:|
| PK | 1,108 | 5,401 | 20.51 |
| K | 2,915 | 8,698 | 33.51 |
| PK + K | 4,023 | 14,099 | 28.53 |
| First grade | 6,153 | 10,922 | 56.34 |

The direct first-grade minus PK/K rate difference is +27.80 lunches per 100 student-days. The first-grade rate exceeds the recorded combined younger-grade rate in all 29 schools and in all 27 schools retained when the two sites with missing PK lunch lines are removed.

## 3. Robustness and interpretation
| Specification | n | b2−b1 (p) | Scatter slope (p) |
|---|---:|---:|---:|
| All in-person schools | 29 | −0.918 (.039) | −0.515 (.241) |
| Remove Stonegate and Woodbury | 27 | −0.591 (.190) | −0.279 (.601) |
| Also require observed PK attendance | 26 | −0.364 (.541) | +0.081 (.903) |
| K and first grade only (no PK) | 29 | −0.437 (.542) | +0.114 (.849) |

The two ADA predictors are strongly correlated (r=.865); the first-grade attendance share ranges only from 33.5% to 53.4%. In particular, schools with more first graders relative to younger pupils tend to have lower younger-grade lunch rates (r=−.377). The grade composition and each school's own take-up rates both contribute to the aggregate lunch rate. The scatter assumes the latter are sufficiently unrelated to composition; the count model also is not robust to school-specific rates related to enrollment patterns. The intercept becomes intercept/total ADA in a ratio model, so the simple scatter is not algebraically identical to the regression with an intercept. Leave-one-school-out checks keep the direction of the coefficient contrast negative (−1.046 to −0.651), although its conventional significance threshold is not consistently met.

This five-day single-district prototype is a falsification check of a proposed estimator, not a general conclusion about every district. The statewide model would combine even more grades and use imperfect attendance proxies, which may add uncertainty. The natural next step is to use Irvine to test a constrained or otherwise adjusted estimator against known grade rates, then validate it in other districts with grade-level data before using statewide estimates to prioritize requests. If no approach recovers the known ordering, request grade-specific lunch counts or target schools that can be compared with credible independent attendance measures.

## Reproduce in R

Run from the repository root. No additional R packages are required.

```sh
Rscript studies/irvine_grade_mixing/code/analyze.R studies/irvine_grade_mixing output/irvine_recheck
```

The included input is the school-grade-day aggregate extracted from the public source PDFs; no individual student records are included. The R analysis independently aggregates it, fits OLS models with HC3 intervals, tests leave-one-school-out sensitivities and renders the figure. R 4.6.0 reproduced the independently computed Python estimates to within 1e-9. The Python script in `code/` rebuilds the input directly from the source PDFs (requires NumPy, pandas, SciPy, Matplotlib, and Poppler). Check the accompanying source hashes before rerunning.

The R script creates `irvine_scatter.png` in the output folder: a plot of each school’s first-grade attendance share against its recorded lunch rate. The fitted line slopes down, with a wide uncertainty band.

## Files
- `irvine_scatter.png`: generated by the R script in the output folder.
- [`results/school_pilot.csv`](results/school_pilot.csv): all inputs and actual rates by school, including PK-reporting flags.
- `daily_grade_lunch.csv`: source-level extracted school-grade-day attendance and lunch values; blanks indicate omitted reported rows.
- [`results/regressions.csv`](results/regressions.csv): all coefficients, robust and conventional SEs/p-values, 95% HC3 CIs.
- [`results/observed_grade_rates.csv`](results/observed_grade_rates.csv): attendance-weighted directly observed rates and omission sensitivity.
- [`results/leave_one_out.csv`](results/leave_one_out.csv): sensitivity to omitting one school at a time.
- `daily_report_audit.csv`, `source_checksums.sha256`: total reconciliation and provenance.
- [`code/analyze.py`](code/analyze.py): rerunnable analysis. Requires Python 3, NumPy, pandas, SciPy, Matplotlib and Poppler's pdftotext; run `python studies/irvine_grade_mixing/code/analyze.py /path/to/Feed-California-Kinders/Irvine output/irvine_python`.
