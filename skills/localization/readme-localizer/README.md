<div align="center">

# 🌐 README Localizer

**Localizes a README while keeping code blocks and links intact.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/readme-localizer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/readme-localizer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/readme-localizer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

The README goes multilingual without going broken: prose translated to the target language while code blocks, commands, URLs, badges, tables, and heading levels survive untouched, technical terms kept in English by documented decision rather than accident, dates and units converted only where prose-safe, and the language-switch note linking every version both ways. Delivered with the correct filename convention and the left-in-English list. For the moment your project's first international user appears.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/readme-localizer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the README and name the language and file tag. |

---

## 🧪 Example

**📨 Input**

```text
Localize a Python README to Bengali (README.bn.md); sections: install (pip commands), usage examples, license MIT.
```

**📬 Output**

> Delivered as README.bn.md with the switch note: এই প্রজেক্টের ডকুমেন্টেশন: English | বাংলা (আপনি এখানে)।
> Structure preserved: every pip command, code block, and the MIT badge untouched; headings translated to the same depth.
> Left-in-English list: pip, virtualenv, requirements.txt (code-adjacent); README and License headings kept bilingual-safe; MIT as-is (license name).
> Locale: dates in prose take Bengali numerals; dates inside commands stay ISO.
> File naming: README.bn.md — the dot-locale convention GitHub renders.

---

## 💡 Tips

- Keep commands and links untouched — a translated URL is a broken link.
- Link all language versions in the header, both ways.

---

## ⚠️ Limitations

- Translates the given file; images with baked-in text need re-rendering.
- Right-to-left layouts may need CSS work beyond markdown.

---

## 🔗 Related skills

- 📝 [README Writer](../../coding/readme-writer/README.md) — write the English base first
- 🌍 [Translation Workflow](../translation-workflow/README.md) — the full quality-control pass

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
