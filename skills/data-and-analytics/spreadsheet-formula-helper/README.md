<div align="center">

# 🧮 Spreadsheet Formula Helper

**Turns a goal stated in words into a working Excel or Google Sheets formula.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/spreadsheet-formula-helper/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/spreadsheet-formula-helper/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/spreadsheet-formula-helper/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe the calculation you want in plain words — or paste a formula that shows an error — and get back a working formula for Excel or Google Sheets, each part explained, the likely errors and their fixes, and a tiny test you can run on sample values. No function-documentation digging required.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/spreadsheet-formula-helper/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your goal in plain words, or paste the broken formula. |

---

## 🧪 Example

**📨 Input**

```text
I need the average of column C, but only for rows where column B says "done".
```

**📬 Output**

> Your formula:
> =AVERAGEIF(B2:B100, "done", C2:C100)
> How it reads: AVERAGEIF looks at B2:B100, keeps the rows where B says done, and averages their C values.
> Common errors: #DIV/0! appears when no row matches — wrap in IFERROR to show a dash instead.
> Quick test: rows (done, 10) and (done, 20) → 15.

---

## 💡 Tips

- Say which app you use — Sheets and Excel differ on a few functions.
- Paste your real column letters so the formula matches exactly.

---

## ⚠️ Limitations

- It writes formulas, not macros or scripts.
- Heavy data modeling may need more than one formula.

---

## 🔗 Related skills

- 🗄️ [SQL Query Explainer](../sql-query-explainer/README.md) — when the data lives in a database
- ⚖️ [Decision Helper](../../productivity/decision-helper/README.md) — for choosing between spreadsheet setups

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
