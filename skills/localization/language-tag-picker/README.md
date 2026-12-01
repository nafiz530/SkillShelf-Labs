<div align="center">

# 🏷️ Language Tag Picker

**Picks correct language and locale tags for content and code.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/language-tag-picker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/language-tag-picker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/language-tag-picker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Picks the right language and locale tags for websites, apps and files. It follows the BCP 47 standard, so you get codes like pt-BR, es-MX, zh-Hant-TW or sr-Latn with the correct case, script and region. You also get how to write them in HTML lang attributes and in systems that use underscores or special folder names.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/language-tag-picker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** List the languages and regions you target, and where the tags will be used. |

---

## 🧪 Example

**📨 Input**

```text
I need language tags for a website: Portuguese for Brazil, Spanish for Mexico, Chinese (Traditional) for Taiwan, and Serbian written in Latin letters. Used in HTML and in Android resource folders.
```

**📬 Output**

```text
Tag List:
| Language | Tag | Notes |
| Brazilian Portuguese | pt-BR | language-region |
| Mexican Spanish | es-MX | language-region |
| Traditional Chinese, Taiwan | zh-Hant-TW | script Hant, region TW |
| Serbian, Latin script | sr-Latn | script needed, Serbian uses two scripts |
Usage Notes: In HTML write <html lang="pt-BR">. The tags use hyphens and the language code is lowercase, script is Title case, region is uppercase.
Android folders use their own style: values-pt-rBR, values-es-rMX, and b+zh+Hant+TW or b+sr+Latn for script tags.
Watch Out: Do not use zh-CN or zh-TW to mean script; use Hans or Hant. Do not write pt_BR in HTML. Avoid made-up tags like en-UK; the correct one is en-GB.
```

---

## 💡 Tips

- Name the region when spelling or vocabulary differs.
- Tell it your platform, such as Android, iOS or HTML.
- Ask for a fallback plan for missing translations.

---

## ⚠️ Limitations

- It cannot check which tags your framework accepts.
- Platform-specific naming may need testing.
- It does not translate or detect the language of text.

---

## 🔗 Related skills

- 💱 [Currency Display Guide](../currency-display-guide/README.md) — Shows how to display currencies and prices for each market
- 🔢 [Plural and Gender Rule Explainer](../plural-and-gender-rule-explainer/README.md) — Explains plural and gender rules to handle in translated text
- 📘 [Localization Style Guide Builder](../localization-style-guide-builder/README.md) — Builds a style guide for translators of one language pair

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
