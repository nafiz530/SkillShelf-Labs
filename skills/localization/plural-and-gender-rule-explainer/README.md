<div align="center">

# 🔢 Plural and Gender Rule Explainer

**Explains plural and gender rules to handle in translated text.**

![Category](https://img.shields.io/badge/Category-Localization-0ea5e9?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/plural-and-gender-rule-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/plural-and-gender-rule-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/plural-and-gender-rule-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Explains how plurals and grammatical gender work in a target language and how to prepare strings for translation. It names the plural categories, gives example numbers, and rewrites your strings as ICU MessageFormat plural and select patterns. It helps developers and translators avoid broken counts, agreement errors and hard-coded grammar in software localization.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/plural-and-gender-rule-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Type the target language and paste the strings that include counts or refer to people. |

---

## 🧪 Example

**📨 Input**

```text
Target language: Russian. Strings: "{count} files deleted" and "You signed in". We use ICU MessageFormat. The second string is shown to the user about themselves.
```

**📬 Output**

```text
Plural Categories: Russian uses four. one - 1, 21, 101 (ends in 1, not 11). few - 2, 3, 4, 22, 24 (ends in 2-4, not 12-14). many - 0, 5, 11, 12, 14, 25, 100. other - fractions like 1.5.
Gender Issues: Russian past-tense verbs change with gender. "You signed in" will differ for masculine and feminine users. If gender is unknown, ask translators for a neutral wording.
Developer Fixes: Replace the first string with {count, plural, one {...} few {...} many {...} other {...}} and give translators all four branches, even if English only has one and other.
For the second string use {gender, select, female {...} male {...} other {...}} with a neutral other branch.
Do not build sentences from pieces, and do not use #-less hand code like count == 1.
Test Values: 0, 1, 2, 5, 11, 21, 22, 25, 1.5 for plurals; female, male, and unknown for gender.
```

---

## 💡 Tips

- Keep placeholders named, such as {count}, not numbered.
- Show the full sentence in context.
- Share the framework so patterns match.

---

## ⚠️ Limitations

- It cannot confirm exact grammar for rare languages.
- It does not translate the strings.
- Framework syntax differs, so test it in your tool.

---

## 🔗 Related skills

- 🏷️ [Language Tag Picker](../language-tag-picker/README.md) — Picks correct language and locale tags for content and code
- 🌍 [Marketing Copy Transcreator](../marketing-copy-transcreator/README.md) — Adapts marketing copy for a new market, not just translates it
- 🧪 [Pseudo-Localization Test Planner](../pseudo-localization-test-planner/README.md) — Plans pseudo-localization tests to expose layout and text bugs

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
