<div align="center">

# 🛠️ Data Pipeline Designer

**Sketches a data pipeline with sources, steps, checks and failure handling.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-pipeline-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-pipeline-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/data-pipeline-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Data Pipeline Designer sketches how data should flow from its sources to where it is used. Describe your sources, destination, schedule and volume and it lays out each ETL or ELT stage, data quality checks, error handling, retries and backfill. It is useful for planning batch pipelines, warehouse loads and reporting feeds before you write any code.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-pipeline-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your data sources, destination, how often it must update, and the data size. |

---

## 🧪 Example

**📨 Input**

```text
Sources: daily orders CSV dropped in cloud storage, payments API (JSON).
Destination: a warehouse table used by a sales dashboard. Needs to be ready by 7am. About 50,000 rows a day.
```

**📬 Output**

```text
Overview: Every night, pull orders and payments, join them, and publish a clean sales table ready before 7am. Flow: storage and API, raw tables, cleaned model, dashboard table.
Stages: 1) Extract at 02:00 with a scheduler such as Airflow or cron. 2) Load raw files unchanged into raw tables with a load date. 3) Transform with SQL, joining on order_id and casting types. 4) Publish by replacing that day's partition in the sales table.
Checks: File exists and is not empty. Row count within 30% of the 7-day average. No duplicate order_id. No null amounts. Payments total matches orders total within 1%.
Failure handling: Retry the API 3 times with backoff. Loads are idempotent, so a rerun replaces the same day and never duplicates. Alert to chat on any failed check and keep yesterday's table visible. Backfill by rerunning for a date range.
Assumptions: 50,000 rows fits a single job. Payments API has a stable order reference. Trade-off: a daily batch is simpler than streaming and fits the 7am need. Left out: personal data masking.
```

---

## 💡 Tips

- Say what breaks if data arrives late.
- List the tools your team already knows.
- Ask for a version with a cheaper option.

---

## ⚠️ Limitations

- It produces a design, not deployable code.
- It cannot see your infrastructure or costs.
- Security and compliance need a separate review.

---

## 🔗 Related skills

- 👥 [Cohort Analysis Planner](../cohort-analysis-planner/README.md) — Designs cohort and retention analysis with the exact queries to run
- 🧮 [Pivot Table Guide](../pivot-table-guide/README.md) — Explains how to build the right pivot table for a question, click by click
- 📖 [Data Dictionary Builder](../data-dictionary-builder/README.md) — Documents every column in a dataset with type, meaning and allowed values

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
