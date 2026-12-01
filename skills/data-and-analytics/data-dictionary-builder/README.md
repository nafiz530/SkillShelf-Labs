<div align="center">

# 📖 Data Dictionary Builder

**Documents every column in a dataset with type, meaning and allowed values.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-dictionary-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-dictionary-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/data-dictionary-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Data Dictionary Builder documents every column in your dataset with its data type, plain-language meaning and allowed values. Paste a header row and a few sample rows and you get a clean data dictionary table you can share with teammates. It is useful for spreadsheets, CSV files, database tables and handover documents.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-dictionary-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your column names and two or three sample rows from the dataset. |

---

## 🧪 Example

**📨 Input**

```text
Columns: order_id, customer_id, order_date, status, total
Row 1: 1001, C-204, 2026-03-02, shipped, 59.90
Row 2: 1002, C-377, 2026-03-02, pending, 12.00
```

**📬 Output**

```text
Dictionary table:
| Column | Type | Meaning | Allowed values |
|---|---|---|---|
| order_id | integer | Unique number of the order | Positive whole numbers, no repeats |
| customer_id | text | Code of the customer who ordered | Format C-number |
| order_date | date | Day the order was placed | YYYY-MM-DD |
| status | category | Where the order is in its life | shipped, pending (Assumed: more values exist) |
| total | decimal | Order amount (Assumed: in one currency) | 0.00 or more |
Open questions: Which currency is total in, and does it include tax or shipping? What other status values exist, such as cancelled or refunded? Can order_date be empty?
```

---

## 💡 Tips

- Include units like dollars, kg or minutes.
- Add sample rows with unusual values to reveal edge cases.
- Share the open questions with whoever owns the data.

---

## ⚠️ Limitations

- It infers from samples and can be wrong about rare values.
- It cannot see full datasets, so ranges may be incomplete.
- It does not validate the data itself.

---

## 🔗 Related skills

- 📝 [Survey Question Writer](../survey-question-writer/README.md) — Writes unbiased survey questions and answer scales for a goal
- 📊 [Dashboard Planner](../dashboard-planner/README.md) — Plans which metrics, charts and filters a dashboard needs for its audience
- 🎯 [KPI Definition Writer](../kpi-definition-writer/README.md) — Defines each metric with formula, source, owner and caveats

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
