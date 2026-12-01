<div align="center">

# ✅ Locale QA Checklist

**Builds a QA checklist for testing a product in a new locale.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/locale-qa-checklist/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/locale-qa-checklist/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/locale-qa-checklist/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Name your product and the new locale, and get a focused QA checklist for testing it. The list covers locale settings, local data, formats, search, fonts and layout, and ends with sign-off rules. It supports localization testing, internationalization testing and launch readiness for apps and websites.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/locale-qa-checklist/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Type the product, its main features and the locale to test. |

---

## 🧪 Example

**📨 Input**

```text
Product: web store with checkout, email receipts and search. Locale: ja-JP. Platforms: Chrome and iPhone.
```

**📬 Output**

```text
Setup Checks:
- Set the browser and device to Japanese and the region to Japan.
- Prepare test data with kanji, hiragana and katakana names.
Functional Checks:
- Checkout accepts family name first and a postal code like 123-4567.
- Prices show yen with no decimals and the correct tax display.
- Search finds items typed in hiragana and katakana, including full-width letters.
- Receipt email shows dates as 2026/04/03 and no broken characters.
Visual Checks:
- No missing glyph boxes in any font.
- Long Japanese strings do not overflow buttons, and lines break correctly without spaces.
Sign-off: All high-risk items pass on both platforms and a native speaker approves the text.
```

---

## 💡 Tips

- Add real local sample data such as names and addresses.
- List your platforms and browsers.
- Mark checks you cannot run.

---

## ⚠️ Limitations

- It cannot run the tests for you.
- Legal and tax requirements need an expert.
- Rare locale rules may be missing.

---

## 🔗 Related skills

- 🎬 [Subtitle Translator](../subtitle-translator/README.md) — Translates subtitles while respecting timing and line length
- 🔍 [Internationalization Readiness Auditor](../internationalization-readiness-auditor/README.md) — Audits code and content for hard-coded text and locale gaps
- 🪞 [Right-to-Left Layout Reviewer](../right-to-left-layout-reviewer/README.md) — Reviews a design for right-to-left language problems

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
