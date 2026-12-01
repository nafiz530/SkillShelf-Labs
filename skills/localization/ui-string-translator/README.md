<div align="center">

# 📱 UI String Translator

**Translates app interface text within length and context limits.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/ui-string-translator/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/ui-string-translator/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/ui-string-translator/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your app strings with keys, limits and short context notes and get translations that fit. Placeholders stay untouched, character counts are checked, and risky plural or gender cases are flagged. It is a practical UI translation and software localization helper for buttons, menus and toast messages.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/ui-string-translator/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste each key, the source text, any max length and a context note, plus the target language. |

---

## 🧪 Example

**📨 Input**

```text
Target German, informal. btn.save: Save (max 10, button). btn.cancel: Cancel (max 10, button). msg.items: {count} items selected (max 24, toast).
```

**📬 Output**

```text
Translations:
| Key | German |
|---|---|
| btn.save | Speichern |
| btn.cancel | Abbrechen |
| msg.items | {count} ausgewaehlt |
Length Check:
- btn.save: 9 of 10
- btn.cancel: 9 of 10
- msg.items: 18 of 24. The long form {count} Elemente ausgewaehlt would be 27 and too long.
Questions:
- Can the toast use a plural rule, or is one form enough? The adjective ausgewaehlt works for any count.
- Do you want umlauts as real characters or escaped in your files?
```

---

## 💡 Tips

- Add a screenshot description for hard strings.
- Give maximum lengths in characters.
- Share your glossary for consistent terms.

---

## ⚠️ Limitations

- It cannot see the real layout, so a visual check is still needed.
- Plural rules for some languages need developer support.
- Counts are estimates in languages with special characters.

---

## 🔗 Related skills

- 💬 [Emoji and Idiom Adapter](../emoji-and-idiom-adapter/README.md) — Adapts idioms and emoji so they make sense in another culture
- 🧭 [Cultural Sensitivity Checker](../cultural-sensitivity-checker/README.md) — Flags images, colors and phrases that may land badly in a market
- ✅ [Locale QA Checklist](../locale-qa-checklist/README.md) — Builds a QA checklist for testing a product in a new locale

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
