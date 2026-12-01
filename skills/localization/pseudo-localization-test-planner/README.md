<div align="center">

# 🧪 Pseudo-Localization Test Planner

**Plans pseudo-localization tests to expose layout and text bugs.**

![Category](https://img.shields.io/badge/Category-Localization-0ea5e9?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/pseudo-localization-test-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/pseudo-localization-test-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/pseudo-localization-test-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Plans pseudo-localization testing for apps and websites. It describes how to transform strings with accents, padding and mirrored text, and which screens to test. The plan lists test cases, expected results, pass criteria and CI automation ideas to find hard-coded text, text expansion, truncation and right-to-left layout bugs early.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/pseudo-localization-test-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the platform, framework, target languages and the key flows you want tested. |

---

## 🧪 Example

**📨 Input**

```text
We have a React checkout flow (cart, address form, payment, confirmation) with strings in JSON files. Planning German, Arabic and Japanese next quarter. We want to find i18n bugs before sending strings to translators. CI runs on every pull request.
```

**📬 Output**

```text
Test Goals: Find hard-coded strings, truncated or overlapping text, strings built by concatenation, broken characters, and layouts that fail in right-to-left.
Pseudo-Locale Rules: 1) Accented: replace letters with accented forms and wrap in brackets, so "Place order" becomes "[Plàcé órdér]". 2) Expanded: add about 40% extra characters for short strings, 30% for longer ones. 3) Mirrored: right-to-left markers to simulate Arabic.
Test Cases: Cart, address form, payment, confirmation. Any text without brackets is hard-coded, so log it. Buttons must show full text with 40% expansion. Fields keep labels and error messages visible. In the mirrored locale, icons, progress bar and the form order must flip.
Also check date, number and currency display, and that long names and addresses with accents save correctly.
Pass Criteria: No unbracketed UI text, no truncation or overlap at 40% expansion, no layout break in mirrored mode, no garbled characters. Block release on any critical defect.
Assumptions: All UI text is in the JSON files, the pseudo-locale can be generated in CI on each pull request, and design allows some elements to grow.
```

---

## 💡 Tips

- Run the pseudo-locale in CI so bugs appear fast.
- Include the longest real strings on each screen.
- Retest after fixes with the same pseudo-locales.

---

## ⚠️ Limitations

- It cannot run the tests for you.
- Expansion estimates are averages, not guarantees.
- Real translations may still reveal different issues.

---

## 🔗 Related skills

- 📘 [Localization Style Guide Builder](../localization-style-guide-builder/README.md) — Builds a style guide for translators of one language pair
- 💱 [Currency Display Guide](../currency-display-guide/README.md) — Shows how to display currencies and prices for each market
- 🔢 [Plural and Gender Rule Explainer](../plural-and-gender-rule-explainer/README.md) — Explains plural and gender rules to handle in translated text

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
