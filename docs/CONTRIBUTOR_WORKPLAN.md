# Your first contribution

Choose **one** of these tasks with the team. You do not have to be familiar with GitHub, R, or Python before your first meeting. We can work through the setup together.

## Option 1: Test a math model (recommended if you like math)

**The question:** Can we estimate how many lunches kindergarten students eat if we only know the total lunches for several grades?

**Why this matters:** In Irvine, we have meal counts for each grade. That means we can check whether a model gives the right answer.

1. Open [the Irvine study](../studies/irvine_grade_mixing/README.md). Read the table of known meal rates.
2. Run the R code using the instructions in that document. R is a free program for working with data. The file contains everything needed for this run.
3. Look at the results. The model predicted a lower rate for first grade than for PK and K, even though their actual recorded rate was higher. Can you explain why?
4. Try a different model. For example, we could require predicted meal rates to be between 0 and 1. Compare the model's answers with the rates we already know.

**What to share:** One small table comparing the model estimates with the known rates, plus a paragraph explaining what worked and what did not. A model that does not work is a valid result.

For a more advanced check, try changing the model without using the known grade-level meal counts as inputs. Test whether results change when missing PK meal records are handled differently.

## Option 2: Help us match school names (no coding needed)

**The question:** Do two different files refer to the same school?

A meal file might say "Lincoln Elementary" while a state file says "Lincoln Elementary School." These could be the same school, but several districts may have a Lincoln Elementary.

1. Download the [list of possible matches](../results/2024_25/fns10_cross_sponsor_tkk_review_priority_2026_11_04.csv).
2. Open it in Excel or Google Sheets. Start with 10 rows marked `UNREVIEWED`. Check the [existing review notes](../results/2024_25/fns10_sponsor_manual_review_ledger_2026_11_04.csv) to avoid repeating someone else's work.
3. Search the [California School Directory](https://www.cde.ca.gov/schooldirectory/) and official school/district pages. Compare names, addresses and the school ID. Check that the school was open in 2024–25.
4. Copy the [review template](linkage_review_template.csv) and fill in your findings for the 10 schools. Write `CONFIRMED`, `REJECTED`, or `UNRESOLVED` for each. Add the website that supports your conclusion.

**What to share:** The review spreadsheet. Never mark a match confirmed based only on similar spelling. It is perfectly fine to leave a case unresolved.

## Option 3: Check what the district files contain

**The question:** Are the meal and attendance files measuring the same children during the same period?

1. Pick [Ventura](ventura_tkk_ada_validation_2026-10.md) or [Lodi](../studies/lodi_2025_26/K5_MEAL_COMPARISONS.md).
2. Use the [data guide](DATA_MAP.md) to download the original file. Open every relevant worksheet.
3. Write down the file name, sheet name, grades, dates, and what each number counts. Is it meals, attendance, or enrollment? Does the file measure a school or an entire district?
4. Check whether the meal and attendance dates match. If something is missing, write down exactly what we would need to request.

**What to share:** One table describing the files and any problems you found. If the dates do not match, do not calculate a rate from them.

## What we want to do next

- Check whether we can estimate grade-level meal rates accurately in more districts.
- Match meal sites to the correct school IDs.
- Use data from the same school year to compare schools.
- Ask for better data when we cannot answer the question with what we have.

You are not expected to solve all these problems at once. Pick one small task and share what you find. See [how we work together](../CONTRIBUTING.md).
