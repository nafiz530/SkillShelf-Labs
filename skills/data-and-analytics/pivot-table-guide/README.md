<div align="center">

# 🧮 Pivot Table Guide

**Explains how to build the right pivot table for a question, click by click.**

![Category](https://img.shields.io/badge/Category-Data%20%26%20Analytics-0e7490?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/pivot-table-guide/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/pivot-table-guide/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/pivot-table-guide/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Pivot Table Guide tells you exactly how to build a pivot table for the question you are trying to answer. Paste your column names and your question, and it gives you which fields go in rows, columns and values, plus click-by-click steps for Excel or Google Sheets. It is made for beginners who want to summarize, group, total or count spreadsheet data without learning every menu.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/pivot-table-guide/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your column headers, two sample rows, and the question you want answered. |

---

## 🧪 Example

**📨 Input**

```text
Excel. Columns: Date, Region, Product, Units, Revenue.
Sample: 2026-01-05, North, Pens, 40, 120.00
Question: what was total revenue for each region in each month?
```

**📬 Output**

```text
Pivot layout: Rows = Region. Columns = Date (grouped by Months). Values = Sum of Revenue. Filters = none.
Click steps:
1. Click any cell inside your data, then choose Insert > PivotTable and press OK.
2. Drag Region into the Rows box.
3. Drag Date into the Columns box. If Excel does not group it, right-click a date, choose Group, pick Months, press OK.
4. Drag Revenue into the Values box. Make sure it says Sum of Revenue (click it > Value Field Settings > Sum if not).
What you'll see: one row per region (North, South...), one column per month (Jan, Feb...) and a Grand Total on the right and bottom.
Check: pick one region and month, filter the raw data to it, add up Revenue, and compare with that pivot cell.
```

---

## 💡 Tips

- Include whether you use Excel or Google Sheets.
- Make sure your data has one header row and no blank rows.
- Ask a follow-up if a step does not match your screen.

---

## ⚠️ Limitations

- It cannot see your file, so steps rely on what you describe.
- Menu names differ across app versions.
- It does not build calculated fields or data models in depth.

---

## 🔗 Related skills

- 🛠️ [Data Pipeline Designer](../data-pipeline-designer/README.md) — Sketches a data pipeline with sources, steps, checks and failure handling
- 📝 [Survey Question Writer](../survey-question-writer/README.md) — Writes unbiased survey questions and answer scales for a goal
- 📊 [Dashboard Planner](../dashboard-planner/README.md) — Plans which metrics, charts and filters a dashboard needs for its audience

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
