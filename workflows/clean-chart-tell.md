# 🗄️ Clean, Chart, Tell

**Chain: Data Cleaning Advisor → Chart Chooser → Data Storyteller.** Turn one messy table into a chart and the paragraph that makes people care.

| | |
|:-|-:|
| **Skills** | [Data Cleaning Advisor](../skills/data-and-analytics/data-cleaning-advisor/README.md) → [Chart Chooser](../skills/data-and-analytics/chart-chooser/README.md) → [Data Storyteller](../skills/data-and-analytics/data-storyteller/README.md) |
| **Best at** | A report deadline and a table nobody trusts yet |
| **Time** | ~10 minutes plus your fixes |

---

## What it is for

You have a rough table (a sheet, a CSV, last month's export) and someone waiting for "a chart and a summary." Three skills split the job: the first finds what is broken in the data, the second picks the chart the question actually needs, and the third writes the paragraph your reader acts on.

## Steps

1. **Load the Data Cleaning Advisor skill.**

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-cleaning-advisor/SKILL.md
   ```

2. **Paste the table and say the goal** ("a chart of monthly sales for the team meeting"). Fix the top two problems in its cleaning plan — perfection is not required, honesty is. Keep the audit; it becomes your caveat list.

3. **Load the Chart Chooser skill** in the same chat:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/chart-chooser/SKILL.md
   ```

4. **Give it the cleaned data and the question** ("show we recovered after the dip"). Note the chart it picks and the takeaway-title it suggests.

5. **Load the Data Storyteller skill**:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-storyteller/SKILL.md
   ```

6. **Hand it the findings, the audience, and the action you want.** Attach the caveats from step 2 — a story that hides its sample size gets caught.

## Sample run

**Input (step 2):** a 24-month sales sheet; dates in two formats, one month double-counted.

**Audit (step 2 output, abridged):**

> Mixed date formats (breaks sorting) · one month entered twice (inflates the trend) · 3 blank rows (cosmetic). Plan: ISO dates, dedupe the doubled month, drop blanks in a copy.

**Chart (step 4 output, abridged):**

> Line chart, monthly revenue; title: Revenue recovered to pre-dip levels by March.

**Story (step 6 output, abridged):**

> The headline: revenue recovered to 4.1M by March after the February dip to 3.2M. Caveat: one month was double-counted in the source and removed; totals restated. Next step: confirm the trend holds in Q2 before re-planning capacity.

## Tips

- Fix only the two problems that would break the chart; the rest are caveats.
- The takeaway title from step 4 usually wants to become the headline of step 6 — let it.

---

[⬅️ All workflows](README.md) · [🏠 SkillShelf Labs](../README.md)
