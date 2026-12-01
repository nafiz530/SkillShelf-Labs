<div align="center">

# 🔍 Internationalization Readiness Auditor

**Audits code and content for hard-coded text and locale gaps.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/internationalization-readiness-auditor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/internationalization-readiness-auditor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/internationalization-readiness-auditor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste code or UI text and the framework, and get a structured i18n audit of hard-coded strings, concatenated sentences, date, number and currency assumptions. Findings come with fixes, severity and a recommended order. It supports internationalization, localization readiness and software globalization planning.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/internationalization-readiness-auditor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code or content and name the language, framework and target locales. |

---

## 🧪 Example

**📨 Input**

```text
Python 3 app, no i18n library yet. Targets: German and Arabic.
msg = "You have " + str(n) + " new message" + ("s" if n != 1 else "")
price = "$" + str(round(total, 2))
date = d.strftime("%m/%d/%Y")
```

**📬 Output**

```text
Assumptions: Only these 3 lines were seen. Python 3, no i18n library, German and Arabic targets.
Findings:
| Issue | Severity | Fix |
|---|---|---|
| Message built by concatenation and manual plural | High | Use ngettext("You have %(n)d new message", "You have %(n)d new messages", n) |
| Price uses a fixed dollar sign and round() | High | Use Babel format_currency(total, currency, locale=loc) with Decimal |
| Date uses fixed %m/%d/%Y | Medium | Use Babel format_date(d, locale=loc) |
Fix Order: 1) Message, since Arabic has six plural forms. 2) Price, which affects money display. 3) Date.
Risks: Moving to gettext needs translation files. Switching to Decimal can change rounding in old reports.
```

---

## 💡 Tips

- Include templates and resource files.
- Say which locales are first.
- Ask for a fix plan by sprint.

---

## ⚠️ Limitations

- It sees only what you paste.
- It cannot run your code or tests.
- Library advice may differ by version.

---

## 🔗 Related skills

- ✅ [Locale QA Checklist](../locale-qa-checklist/README.md) — Builds a QA checklist for testing a product in a new locale
- 🧹 [Translation Memory Cleaner](../translation-memory-cleaner/README.md) — Cleans duplicates and conflicts from a translation memory
- 🌐 [Date and Number Format Guide](../date-and-number-format-guide/README.md) — Shows how dates, numbers and currencies differ by locale

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
