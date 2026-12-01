<div align="center">

# 👥 Cohort Analysis Planner

**Designs cohort and retention analysis with the exact queries to run.**

![Category](https://img.shields.io/badge/Category-Data%20%26%20Analytics-0e7490?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/cohort-analysis-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/cohort-analysis-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/cohort-analysis-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Cohort Analysis Planner designs a retention analysis from your product and tables. It defines the cohorts, chooses the retention metric, writes the SQL query to produce a cohort table, and explains how to read the result. Use it for signup retention, repeat purchase analysis, churn studies and product engagement over time.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/cohort-analysis-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your product, the retention question, and the table and column names you have. |

---

## 🧪 Example

**📨 Input**

```text
Tables: users(user_id, signup_date), events(user_id, event_date).
Question: of the people who sign up each month, how many are still active in later months? PostgreSQL.
```

**📬 Output**

```text
Cohort definition: users grouped by the month of signup_date.
Metrics: retention in month N = users with any event in month N (N months after signup month) divided by cohort size. Month 0 is the signup month.
Query:
WITH c AS (SELECT user_id, DATE_TRUNC('month', signup_date) AS cohort FROM users),
a AS (SELECT DISTINCT user_id, DATE_TRUNC('month', event_date) AS m FROM events)
SELECT c.cohort::date, (EXTRACT(YEAR FROM a.m) - EXTRACT(YEAR FROM c.cohort)) * 12 + EXTRACT(MONTH FROM a.m) - EXTRACT(MONTH FROM c.cohort) AS month_n, COUNT(DISTINCT a.user_id) AS active
FROM c JOIN a ON a.user_id = c.user_id AND a.m >= c.cohort
GROUP BY 1, 2 ORDER BY 1, 2;
Reading the table: each row is one cohort and month_n. Divide active by the month_n = 0 value of the same cohort to get retention percent. Expect month 0 near 100 percent only if signup creates an event.
Assumptions: any event means active. The newest month is partial, so exclude it. Dates share one time zone. Users with no events are not counted in month 0 here.
```

---

## 💡 Tips

- Name your SQL dialect up front.
- Decide what counts as active before running anything.
- Plot the final table as a heatmap.

---

## ⚠️ Limitations

- It cannot run the query or see your data.
- Dialect differences may need small edits.
- It does not explain why users leave, only when.

---

## 🔗 Related skills

- 📐 [Statistical Test Picker](../statistical-test-picker/README.md) — Chooses the right statistical test for the data and checks its assumptions
- 🛠️ [Data Pipeline Designer](../data-pipeline-designer/README.md) — Sketches a data pipeline with sources, steps, checks and failure handling
- 📝 [Survey Question Writer](../survey-question-writer/README.md) — Writes unbiased survey questions and answer scales for a goal

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
