<div align="center">

# 🧹 Translation Memory Cleaner

**Cleans duplicates and conflicts from a translation memory.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/translation-memory-cleaner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/translation-memory-cleaner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/translation-memory-cleaner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste translation memory rows and get a cleaned list with duplicates merged and conflicts flagged for review. Spacing and case issues are fixed and every change is reported, so nothing disappears silently. It is a practical TM cleanup and translation memory maintenance helper for translators and localization managers.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/translation-memory-cleaner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your TM rows as source and target pairs and name the language pair. |

---

## 🧪 Example

**📨 Input**

```text
EN to FR
Save | Enregistrer
Save | Sauvegarder
Cancel | Annuler
cancel | Annuler
Log in | Se connecter
Log in |  Se connecter
```

**📬 Output**

```text
Duplicates Removed: Log in | Se connecter appeared twice. One row kept.
Conflicts: Save has two targets, Enregistrer and Sauvegarder. Both kept until a reviewer chooses.
Normalizations:
- Trailing and double spaces removed from the second Log in row.
- cancel merged into Cancel. Assumption: case differences are not meaningful here.
Cleaned Memory:
| Source | Target |
|---|---|
| Save | PENDING (Enregistrer or Sauvegarder) |
| Cancel | Annuler |
| Log in | Se connecter |
```

---

## 💡 Tips

- Include dates so newer entries can win.
- Work in small batches.
- Keep a backup of the original export.

---

## ⚠️ Limitations

- It cannot judge translation quality without a linguist.
- Very large files must be split.
- Tags and file formats may need a dedicated tool.

---

## 🔗 Related skills

- 🔍 [Internationalization Readiness Auditor](../internationalization-readiness-auditor/README.md) — Audits code and content for hard-coded text and locale gaps
- 🪞 [Right-to-Left Layout Reviewer](../right-to-left-layout-reviewer/README.md) — Reviews a design for right-to-left language problems
- 📖 [Bilingual Glossary Starter](../bilingual-glossary-starter/README.md) — Starts a two-language glossary from a word list

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
