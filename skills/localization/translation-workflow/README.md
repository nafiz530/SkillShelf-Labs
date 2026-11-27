<div align="center">

# 🌍 Translation Workflow

**Runs a full translation pass: translate, back-check, and glossary-verify.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/translation-workflow/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/translation-workflow/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/translation-workflow/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

A translation run with the quality control visible: segmentation and translation in the audience's register, a separate back-check pass that flags meaning-drift (not mere difference), glossary discipline with new terms marked for your approval, locale conversions (dates, numbers, units, name order) handled, and the ambiguity list — the spots where the source itself was unclear, with the choice made and flagged. Translation as a workflow, not a vibe.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/translation-workflow/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Provide the text, the target language, a glossary if any, and the audience. |

---

## 🧪 Example

**📨 Input**

```text
Translate to English for a formal brochure: 'অতিথি অপেক্ষা' — a room-sign context. Glossary: অতিথি must stay guest everywhere, never visitor.
```

**📬 Output**

> Translation: Guest waiting area.
> Back-check note: অপেক্ষা covers both the act and the place; the first pass (waiting for guests) drifted — fixed to the place-reading, since signage context points there.
> Glossary: held — guest, per glossary law.
> Locale: nothing to convert; if it were a price, ৳1,200 would become Tk 1,200 in this register.
> Ambiguity list: the source could also mean the act of guests waiting (verb-reading); choice made: the place (noun-reading), flagged for the user's confirmation.

---

## 💡 Tips

- Give the glossary upfront; consistent terms are half the quality.
- Say the register — formal, UI, ad — it changes the verbs.

---

## ⚠️ Limitations

- Quality control within the chat; certified translation is a human professional's signature.
- Poetry and legalese need specialists beyond this workflow.

---

## 🔗 Related skills

- 🗂️ [Glossary Builder](../glossary-builder/README.md) — build the term law first
- ✒️ [Proofreader](../../writing/proofreader/README.md) — the target-language polish pass

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
