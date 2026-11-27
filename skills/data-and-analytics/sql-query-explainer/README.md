<div align="center">

# 🗄️ SQL Query Explainer

**Explains any SQL query clause by clause and shows what the results will look like.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/sql-query-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/sql-query-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/sql-query-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a SQL query and get a plain-English walkthrough: every clause explained in execution order, what the result rows mean, which parts are risky or expensive, and a cleaner rewrite when one helps. Built for analysts, students, and anyone meeting a stranger's query in a code review.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/sql-query-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the SQL query (and the table schema or engine if you have them). |

---

## 🧪 Example

**📨 Input**

```text
SELECT city, SUM(total) AS total_sales
FROM orders
GROUP BY city
HAVING SUM(total) > 5000;
```

**📬 Output**

> Clause by clause: FROM picks the orders table; GROUP BY bundles rows per city; SUM adds each bundle's totals; HAVING drops cities under 5000; SELECT lists the surviving cities and their sums.
> What you get: one row per city that sold more than 5000 — columns city and total_sales.
> Watch out: no ORDER BY, so cities come back in arbitrary order.
> A cleaner version: add ORDER BY total_sales DESC to rank the cities.

---

## 💡 Tips

- Paste the schema too — column meanings make the walkthrough sharper.
- Ask for the execution-order version to see how the database actually runs it.

---

## ⚠️ Limitations

- It explains and rewrites queries; it cannot run them or see your data.
- Engine-specific quirks need the engine named.

---

## 🔗 Related skills

- 🧽 [Data Cleaning Advisor](../data-cleaning-advisor/README.md) — when the data feeding the query is the real problem
- 🔎 [Regex Explainer](../../coding/regex-explainer/README.md) — the same piece-by-piece treatment for regex
- 🧮 [Spreadsheet Formula Helper](../spreadsheet-formula-helper/README.md) — when the data lives in a sheet, not a database

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
