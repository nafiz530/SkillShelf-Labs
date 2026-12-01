<div align="center">

# 🏷️ CSV Column Namer

**Suggests clean, consistent column names and fixes messy headers.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/csv-column-namer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/csv-column-namer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/csv-column-namer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a messy header row and get a clean, consistent set of column names. The skill fixes spaces, special characters, mixed capitalization and vague abbreviations in CSV, Excel and Google Sheets files. It works for SQL tables, pandas DataFrames and shared spreadsheets, and it tells you which names are guesses.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/csv-column-namer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your header row, and one sample data row if you can. |

---

## 🧪 Example

**📨 Input**

```text
Order ID, Cust Name , E-mail Address, Order Date (MM/DD), Total $$, Qty., Ship-To ZIP
```

**📬 Output**

```text
Name Table:
| Original | New name |
|---|---|
| Order ID | order_id |
| Cust Name | customer_name |
| E-mail Address | email_address |
| Order Date (MM/DD) | order_date |
| Total $$ | total_usd |
| Qty. | quantity |
| Ship-To ZIP | ship_to_zip |
Naming Rule: lowercase snake_case, no symbols, abbreviations spelled out.
Watch Outs:
- 'Total $$' is assumed to be US dollars. Confirm the currency.
- 'Order Date (MM/DD)' has no year, so sorting across years will fail. Ask for a full date.
- Keep ZIP as text so leading zeros are not lost.
```

---

## 💡 Tips

- Name your target tool so the style fits, such as SQL or pandas.
- Add a sample row so units and formats are clear.
- Keep a copy of the old-to-new table as documentation.

---

## ⚠️ Limitations

- It cannot see your full dataset, only what you paste.
- Domain jargon may be guessed wrong without context.
- It does not rename columns in your file for you.

---

## 🔗 Related skills

- 🏛️ [Data Governance Starter](../data-governance-starter/README.md) — Drafts roles, rules and access levels for managing shared data
- 📊 [Chart Title Writer](../chart-title-writer/README.md) — Writes clear, honest chart titles and captions that state the takeaway
- 🔎 [Outlier Explainer](../outlier-explainer/README.md) — Looks at flagged outliers and lists likely causes and what to check

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
