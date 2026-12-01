<div align="center">

# 💱 Currency Display Guide

**Shows how to display currencies and prices for each market.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/currency-display-guide/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/currency-display-guide/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/currency-display-guide/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Explains how to display currencies and prices correctly for each country or market. It shows thousands and decimal separators, symbol position, spacing and decimal places, with the same example amount in every locale. It helps web stores, apps and invoices avoid confusing price formatting, wrong currency symbols and rounding errors.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/currency-display-guide/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Type the markets you sell in and one example price. |

---

## 🧪 Example

**📨 Input**

```text
Show me how to display the amount 1234567.8 for the US, Germany, Japan and India. It is a web store.
```

**📬 Output**

```text
Format by Market (same number, formatting only, no conversion):
| Market | Locale | Currency | Display |
| US | en-US | USD | $1,234,567.80 |
| Germany | de-DE | EUR | 1.234.567,80 € |
| Japan | ja-JP | JPY | ¥1,234,568 |
| India | en-IN | INR | ₹12,34,567.80 |
Display Tips: Use the currency's own decimals (yen has none). Germany uses a period for thousands, a comma for decimals and the symbol after the number with a space. India groups the last three digits, then pairs.
Code idea: new Intl.NumberFormat('de-DE', {style:'currency', currency:'EUR'}).format(amount).
Watch Out: A bare $ can mean USD, CAD or AUD, so add a code where markets overlap. Never format by string replacement. Convert amounts with real exchange rates separately.
```

---

## 💡 Tips

- Give the markets by country or locale, such as de-DE.
- Say if the price appears in a table or an invoice.
- Ask for code in your language to format it.

---

## ⚠️ Limitations

- It does not convert currencies or give exchange rates.
- Some regional style rules vary by company or law.
- It cannot test your page rendering.

---

## 🔗 Related skills

- 🧪 [Pseudo-Localization Test Planner](../pseudo-localization-test-planner/README.md) — Plans pseudo-localization tests to expose layout and text bugs
- 🏷️ [Language Tag Picker](../language-tag-picker/README.md) — Picks correct language and locale tags for content and code
- 🌍 [Marketing Copy Transcreator](../marketing-copy-transcreator/README.md) — Adapts marketing copy for a new market, not just translates it

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
