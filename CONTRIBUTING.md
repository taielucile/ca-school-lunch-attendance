# Contributing research

Start with the [onboarding guide](docs/START_HERE.md) and [starter tasks](docs/CONTRIBUTOR_WORKPLAN.md).

## Setup

```sh
git clone https://github.com/taielucile/ca-school-lunch-attendance.git
cd ca-school-lunch-attendance
git switch -c your-name/short-task
python -m unittest discover -s tests -p 'test_*2526.py' -v
```

Install R if using the district R scripts. The minimal Irvine reproduction only needs base R:

```sh
Rscript studies/irvine_grade_mixing/code/analyze.R studies/irvine_grade_mixing output/irvine_recheck
```

Compare generated output with the [reference](studies/irvine_grade_mixing/results/). For a full statewide rebuild use the [source guide](data/README.md). Original raw data are not expected to be committed.

## Workflow

1. Agree on a small question and deliverable with the team. Check what has already been done to avoid duplicate work.
2. Use a separate Git branch, retain raw files unchanged, and write new outputs to `output/` or a dated study folder. Avoid editing archived results in place.
3. Document the exact source version, year, unit, filter, assumptions, matched/unmatched counts and missingness. CDS and source IDs remain strings; retain raw names alongside normalized names.
4. Add a reproducibility command, simple test or known-answer comparison, and a short results note. For linkage, require independent evidence for matches. For meal-rate modeling, distinguish a direct rate from an estimated coefficient.
5. Submit a pull request or share the branch with the maintainer for review. Include what changed, how you tested it, what remains uncertain, and any decisions the team needs to make.

## Research integrity and privacy

This is a public companion repository. Do not commit identifiable student records, private correspondence, credentials, unpublished team-controlled documents, or district files without authorization. Put approved public-source derived outputs in the relevant study folder. Keep raw files and access-controlled materials in their authorized locations. Never treat suppression as zero, or score-based school links as verified matches.

A negative result or a method that fails a validation test is useful. Record it plainly and retain the evidence.
