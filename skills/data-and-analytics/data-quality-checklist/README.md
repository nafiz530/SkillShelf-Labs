<div align="center">

# ✅ Data Quality Checklist

**Gives a checklist to test a dataset for gaps, duplicates and errors.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-quality-checklist/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-quality-checklist/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/data-quality-checklist/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a dataset and get a checklist to test it for missing values, duplicate rows, wrong data types, outliers and inconsistent categories. Each check says how to run it in a spreadsheet, and the list ends with a suggested fix order. It is a good first step for data cleaning before analysis or reporting.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-quality-checklist/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the column names, row count and what the data will be used for. |

---

## 🧪 Example

**📨 Input**

```text
Dataset: orders.csv, about 5,000 rows. Columns: order_id, order_date, amount, country. Source is a shop export. Use is a monthly revenue report.
```

**📬 Output**

```text
Quick Checks:
- Row count matches the export (about 5,000)?
- Blank cells per column. Any blank order_id or amount?
- Duplicate rows, and duplicate order_id values.
Column Checks:
- order_id: unique, same length and format.
- order_date: all valid dates, none in the future, none before the shop opened.
- amount: numbers only, no text, review negatives and zeros (refunds?), check the top 10 values.
- country: list unique values and merge variants like 'US' and 'USA'.
Red Flags: duplicate order_id values, amounts stored as text, dates outside the reporting month.
Fix Order: 1) remove true duplicates, 2) fix amount types, 3) filter to the month, 4) standardize country.
```

---

## 💡 Tips

- Include the source system so source-specific traps are flagged.
- State the purpose, since payments need stricter checks than charts.
- Run the quick checks before the column checks.

---

## ⚠️ Limitations

- It cannot open or scan your file.
- Checks are general and may miss domain-specific rules.
- It does not fix the data, only lists what to test.

---

## 🔗 Related skills

- 📊 [Chart Title Writer](../chart-title-writer/README.md) — Writes clear, honest chart titles and captions that state the takeaway
- 🔎 [Outlier Explainer](../outlier-explainer/README.md) — Looks at flagged outliers and lists likely causes and what to check
- 🔮 [Forecast Sanity Checker](../forecast-sanity-checker/README.md) — Reviews a forecast for unrealistic assumptions and missing risks

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
