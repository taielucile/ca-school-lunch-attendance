# Where to find the data

Updated December 22, 2026. A file may contain only part of what we need. Start by checking the year, the grade, and what each number counts. The full [input guide](../data/README.md) records download locations, file hashes, and older reproduction commands.

## Statewide records

| Source | Year | What the file contains | What it cannot tell us |
| --- | --- | --- | --- |
| [CDE Census Day enrollment 2024–25](https://www3.cde.ca.gov/demo-downloads/census/cdenroll2425.txt) | 2024–25 | School/grade enrollment on Census Day | Attended student-days |
| [CDE Absenteeism by Reason 2024–25](https://www3.cde.ca.gov/demo-downloads/attendance/absenteeismreason25-v2.txt) | 2024–25 | School/grade group, including combined TK/K absence days | Separate TK and K absence days or exact exposure dates |
| [FNS10 school meal claims](https://github.com/whippedfruit/Feed-California-Kinders/blob/ecf0e82fa37a2cc56aee8430416ab2256560c47c/Statewide/DR-20260729-160143%20EXT_PRA_Penner_SNP_FNS10Meals.xlsx) | 2024–25 | Sponsor/site/month and meal-program counts | Meal counts by grade; stable CDS keys not established |
| [CBEDS school schedules](https://github.com/whippedfruit/Feed-California-Kinders/blob/ecf0e82fa37a2cc56aee8430416ab2256560c47c/Statewide/CA_sites_cbedsora24b.txt) | 2024–25 | School-level program and full-/part-day K fields | Actual meal consumption or attended days |
| [CDE Census Day enrollment 2025–26](https://www3.cde.ca.gov/demo-downloads/census/cdenroll2526.txt) and [Absenteeism by Reason 2025–26](https://www3.cde.ca.gov/demo-downloads/attendance/absenteeismreason26.txt) | 2025–26 | Enrollment plus grouped absences, used for ADA proxies | Actual school-by-grade daily attendance |
| [California School Directory](https://www.cde.ca.gov/ds/si/ds/pubschls.asp) | Current/dated snapshot | CDS, official school name/address/status | Whether FNS10 site actually serves that school |

Use 2024–25 meals with 2024–25 attendance. Use 2025–26 meals with 2025–26 attendance. Never divide a meal count from one school year by attendance from a different year. Store identifiers as text, keep missing/suppressed cells missing, and preserve raw labels.

## District source records

| District | Source directory | Dates and level of detail | Status / caution |
| --- | --- | --- | --- |
| Irvine | [Source PDFs and extracted attendance CSV](https://github.com/whippedfruit/Feed-California-Kinders/tree/ecf0e82fa37a2cc56aee8430416ab2256560c47c/Irvine) | Nov 3–7, 2025, school/grade/day | Grade-specific recorded lunch and attendance; PK omissions flagged. [Reproduce](../studies/irvine_grade_mixing/README.md). |
| Ventura | [Grade-level extracted workbooks](https://github.com/whippedfruit/Feed-California-Kinders/tree/ecf0e82fa37a2cc56aee8430416ab2256560c47c/Ventura%20Unified/extracted%20data) | 2025–26; attendance workbook Aug 13, 2025 to Jun 4, 2026 | Grade-level ADA and meal records; check periods and school/grade mapping separately. |
| Lodi | [District workbooks](https://github.com/whippedfruit/Feed-California-Kinders/tree/ecf0e82fa37a2cc56aee8430416ab2256560c47c/Lodi/cleaned%20data) | 2025–26, school/grade meal counts; school-level ADA and eligibility records | Need precise date alignment and TK coding; [study and R figures](../studies/lodi_2025_26/K5_MEAL_COMPARISONS.md). |
| Ojai, Chino, Davis, Oak Park, Elk Grove, Ontario-Montclair | [Audited source inventory](meal_source_district_coverage_audit_2026_10_30.md) | Different windows and definitions | Candidate sources only; not all usable. Check grade code, meal unit, attendance granularity and service dates. |

GitHub's workbook preview may be unavailable for large Excel files. Open the linked workbook and click **View raw** or **Download raw file** to download the original, then inspect all tabs in Excel or read them in R/Python. Do not infer the contents from file names. The pinned team source commit makes these source paths reproducible.

## Where analyses live

- [Results guide](../results/README.md): statewide extracts, district schools, crosswalk candidate queues.
- [Data dictionary for 2025–26](reading_2025_26_files.md): exact column definitions.
- [Methods](denominator_method_note.md): why 180 days is a benchmark rather than observed exposure.
- [Reproduction guide](../data/README.md): run commands, source checksums and required original inputs.

Before comparing two files, check: are they about the same school, grade and dates? Do the numbers count the same thing? Are they actual reported values or estimates? Are any values missing?
