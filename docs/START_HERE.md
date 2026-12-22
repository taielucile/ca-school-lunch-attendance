# Welcome to the project!

Updated December 22, 2026.

Imagine two children in the same school. One is in kindergarten and leaves school before lunch. The other is in first grade and stays for the full day. Do both children have the same opportunity to eat school meals?

That is the kind of question we study in **Feed California Kinders**, a research project led by Professor Andrew Penner. Taiel Lucile maintains this companion repository.

## 1. What are we trying to find out?

California schools provide free meals to students. We want to understand whether younger children have the same access to breakfast and lunch as older children. We are interested in whether half-day and full-day school schedules make a difference.

We cannot answer this question by looking at meal counts alone. A school with more students will probably serve more meals. We also need to know how many students were at school when meals were served.

## 2. How do we measure meal rates?

Let's say kindergarten students attended school for a total of 500 days. The school served 300 lunches to kindergarten students during those days.

**300 ÷ 500 × 100 = 60 lunches per 100 attended student-days.**

This does not mean 60% of individual children ate lunch. A child who eats lunch five times is counted five times.

Now imagine the school only tells us it served 1,000 lunches across *all* grades. We do not know how many of those lunches went to kindergarten. That is one of our biggest challenges.

### Words you will see often

| Word | Meaning |
| --- | --- |
| TK | Transitional kindergarten, a grade before kindergarten. Some files label younger children PK or Preschool. We check what each label means. |
| K | Kindergarten |
| Census enrollment | How many students were enrolled on one specific day |
| Student-days | The total number of days students attended. 20 students attending 5 days = 100 student-days. |
| ADA | Average daily attendance: the average number of students attending school each day |
| ADP | Average daily meal participation: the average number of meals recorded per day |
| CDS code | A 14-digit school ID used by California. Keep it as text so the first zeros are not lost. |
| FNS10 | California's meal claims file. It counts breakfasts and lunches by site and month, not by grade. |

## 3. How has the project developed?

**September: Figuring out how to measure meal participation.** We began by looking at the attendance and enrollment information available from California and from districts like Irvine and Lodi. We needed a reliable way to compare meal counts when schools had different numbers of students and different attendance patterns. Because the statewide files did not give us actual attended days for each grade, we explored several ways to estimate attendance.

**October: Checking whether those estimates were reasonable.** We looked more closely at how each district collected and reported its data. Irvine gave us a useful short period of actual attendance, and Ventura gave us a way to compare annual estimates with district-reported attendance. We also explored how the attendance estimates could be used across more California schools. This helped us understand which comparisons were possible and where we still needed better data.

**November: Comparing meal participation within districts.** With a clearer understanding of the attendance data, we worked on district-level meal comparisons and reports. In Ventura, we could look at differences between grades using district attendance information. Lodi was more complicated because we had meal counts by grade but attendance information for the school as a whole. We developed grade-level attendance estimates and used them to compare kindergarten with grades 1–5, while documenting the limitations.

**December: Bringing the district work together and thinking about California statewide.** We've been revisiting the attendance assumptions and comparing what the district findings tell us. The next challenge is that California's statewide meal counts combine grades. We are testing whether we can estimate participation for the younger grades using data from districts where we already know the answer. This will help us decide what analyses are possible and what additional data the team needs.

## 4. What have we learned?

**Irvine:** We have meals and attendance by grade for five school days, November 3–7, 2025. Younger students (PK and K combined) had about 29 recorded lunches per 100 days attended. First graders had about 56. We then hid the grade-level meal counts and tested whether a model using total lunches and attendance by grade could recover that difference. It did not. We need a better method before using it statewide.

**Ventura:** We compared the actual attendance reported by the district with two estimates for 17 schools. One estimate was closer to the actual total. We cannot assume it will be equally accurate in other districts.

**Lodi:** We compared grades K–5 in 31 schools. Using one method to estimate attendance, kindergarten had the lowest overall breakfast and lunch rates. Different ways of estimating attendance can change the comparison. We still need to confirm which days the meal counts cover and how TK meals are coded.

**California:** We can estimate attendance for many schools, but we are missing two things: reliable identifiers linking each meal site to the correct school, and statewide meal counts by grade. We have not calculated a reliable statewide kindergarten meal rate.

## 5. What can you do first?

You do not have to read every file in this repository. Start with these three things:

1. Read [our data guide](DATA_MAP.md). It explains where the original files are and what they measure.
2. Open [the Irvine pilot](../studies/irvine_grade_mixing/README.md). The example at the top explains why school totals are difficult to use.
3. Pick a small task from [the first-task guide](CONTRIBUTOR_WORKPLAN.md). You do not need to do all three.

If you would like to read the existing Irvine, Ventura, or Lodi reports, ask the team for access. You do not need to recreate them.

We are still learning from the data. It is okay for a check to show that our first idea does not work. Knowing what the data cannot tell us is useful too.
