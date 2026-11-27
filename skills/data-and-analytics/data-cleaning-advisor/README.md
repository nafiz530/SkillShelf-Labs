<div align="center">

# 🧽 Data Cleaning Advisor

**Audits a messy table and returns an ordered cleaning plan before any analysis.**

![Category](https://img.shields.io/badge/Category-Data%20%26%20Analytics-0e7490?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-cleaning-advisor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-cleaning-advisor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/data-cleaning-advisor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your messy table and say what you want to do with it. You get back an audit (duplicates, missing values, mixed types, unit and spelling chaos, each scored by how badly it would break your goal), an ordered cleaning plan, warnings where a step could destroy information, and prevention tips so the mess does not come back. The pre-flight check before any chart or sum.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/data-cleaning-advisor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the table (CSV or text) and say what you want to do with it. |

---

## 🧪 Example

**📨 Input**

```text
A pasted order table: dates in three formats, totals mixed with text like 1,200 tk, one city spelled three ways, 12 fully empty rows.
```

**📬 Output**

> Audit: mixed date formats (breaks sorting), currency mixed with text (breaks sums), 3 spellings of one city (skews group counts), 12 empty rows (cosmetic).
> Cleaning plan: 1) standardize dates to ISO; 2) move units and currency into a separate column, keep numbers pure; 3) map city spellings with a small lookup; 4) move empty rows to a copy, not the original.
> Prevention: one date format at entry, numeric-only cells, a dropdown for city.

---

## 💡 Tips

- Say the goal — cleaning for a chart is not cleaning for a join.
- Keep the original; clean a copy.

---

## ⚠️ Limitations

- It plans; it does not run the cleaning on your file.
- Very large tables need a representative slice pasted in.

---

## 🔗 Related skills

- 📊 [Chart Chooser](../chart-chooser/README.md) — the next step after a clean table
- 📖 [Data Storyteller](../data-storyteller/README.md) — when the clean data needs a narrative

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
