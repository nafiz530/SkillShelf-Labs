<div align="center">

# 🌐 Date and Number Format Guide

**Shows how dates, numbers and currencies differ by locale.**

![Category](https://img.shields.io/badge/Category-Localization-0ea5e9?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/date-and-number-format-guide/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/date-and-number-format-guide/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/date-and-number-format-guide/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a date, number or price and the countries you care about, and see exactly how each place writes it. This locale format guide covers decimal and thousands separators, date order, currency symbols and digit grouping. It helps developers, writers and spreadsheet users avoid mix-ups like day and month swapped.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/date-and-number-format-guide/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Type the value (a date, number or amount) and the locales you need. |

---

## 🧪 Example

**📨 Input**

```text
Show 1234567.89 and the date 3 April 2026 for US, Germany, Japan and India.
```

**📬 Output**

```text
Locale Table:
| Locale | Number | Date |
|---|---|---|
| US | 1,234,567.89 | 04/03/2026 (month/day/year) |
| Germany | 1.234.567,89 | 03.04.2026 (day.month.year) |
| Japan | 1,234,567.89 | 2026/04/03 (year/month/day) |
| India | 12,34,567.89 | 03/04/2026 (day/month/year) |
Common Traps:
- 03/04/2026 is April 3 in India but March 4 in the US.
- Germany swaps the comma and the dot.
- India groups digits as 12,34,567 (lakh style), not in threes.
Safe Choice: Store dates as 2026-04-03 (ISO 8601) and numbers as plain 1234567.89, then let a locale library format them for display.
```

---

## 💡 Tips

- Write the date as a full word, like 3 April 2026, to avoid ambiguity.
- Name the country, not only the language.
- Ask for a spreadsheet or code format after you pick one.

---

## ⚠️ Limitations

- It lists common conventions and cannot see your system settings.
- Some regions use several accepted formats.
- It does not convert currencies or time zones.

---

## 🔗 Related skills

- 🪞 [Right-to-Left Layout Reviewer](../right-to-left-layout-reviewer/README.md) — Reviews a design for right-to-left language problems
- 📖 [Bilingual Glossary Starter](../bilingual-glossary-starter/README.md) — Starts a two-language glossary from a word list
- 📱 [UI String Translator](../ui-string-translator/README.md) — Translates app interface text within length and context limits

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
