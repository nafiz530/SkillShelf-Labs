<div align="center">

# 🧮 Spreadsheet Error Finder

**Finds likely errors in a pasted spreadsheet table.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/spreadsheet-error-finder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/spreadsheet-error-finder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/spreadsheet-error-finder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a table copied from Excel or Google Sheets and get a list of likely mistakes. It recalculates totals, spots duplicates, negatives, outliers, blanks and inconsistent dates or formats, and explains why each looks wrong. It is a quick spreadsheet error checker and data cleaning helper for reports, budgets and order lists.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/spreadsheet-error-finder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the table as text with its header row, and say what any total columns should equal. |

---

## 🧪 Example

**📨 Input**

```text
Item | Qty | Price | Total
Pens | 10 | 2.50 | 25.00
Paper | 5 | 4.00 | 200.00
Tape | -3 | 1.20 | -3.60
Pens | 10 | 2.50 | 25.00
```

**📬 Output**

```text
Likely Errors:
1. Row 2 (Paper), Total = 200.00.
2. Row 3 (Tape), Qty = -3.
3. Row 4 (Pens), repeated from row 1.
Why Suspicious:
1. 5 x 4.00 = 20.00, so the total is 10 times too high, probably a decimal slip.
2. A negative quantity may be a return, but nothing else marks it as one. Total -3.60 matches -3 x 1.20, so it is consistent but unusual.
3. Same item, quantity and price as row 1, which may be a double entry.
Suggested Check:
1. Confirm the Paper total against the order and fix it to 20.00 if correct.
2. Ask whether Tape was a return; if not, correct the sign.
3. Check the source for a second Pens order before deleting row 4.
```

---

## 💡 Tips

- Include the header row.
- Tell it which columns are formulas.
- Check the flagged cells in the original, not the paste.

---

## ⚠️ Limitations

- It cannot see hidden formulas, only the pasted values.
- Large tables may be checked only in part.
- Valid unusual values can be flagged by mistake.

---

## 🔗 Related skills

- 🧪 [Causal Claim Checker](../causal-claim-checker/README.md) — Tests whether a data story really shows cause and effect
- 📈 [Simple Statistics Explainer](../simple-statistics-explainer/README.md) — Explains mean, median, spread and correlation using your numbers
- 🧩 [Segment Analysis Planner](../segment-analysis-planner/README.md) — Plans how to split users or customers into useful segments

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
