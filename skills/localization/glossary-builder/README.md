<div align="center">

# 🗂️ Glossary Builder

**Builds a bilingual glossary from your texts, with term rules.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/glossary-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/glossary-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/glossary-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Text pairs in, a working glossary out: recurring terms extracted with their translations as actually used, each carrying a rule (the fixed translation, the forbidden variants, when register changes it), domain-sense notes preventing the bank/river class of crime, conflicts surfaced for your ruling rather than silently resolved, and a usage-rule summary any translator can follow on day one. The law that keeps your translations consistent.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/glossary-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Provide text pairs, the domain, and any existing terms to extend. |

---

## 🧪 Example

**📨 Input**

```text
Domain: school software. Pairs: grade → মার্ক in one text, গ্রেড in another; attendance sheet → হাজিরা খাতা; dashboard → ড্যাশবোর্ড.
```

**📬 Output**

> Glossary (excerpt): attendance sheet → হাজিরা খাতা — forbidden: উপস্থিতি শীট (used once, rejected for naturalness). dashboard → ড্যাশবোর্ড — note: technical UI term, English preferred.
> Conflict list: grade — মার্ক vs গ্রেড. Proposed ruling: মার্ক for scores (exam numbers), গ্রেড for levels (A/B/C or class year) — both correct with different senses; the user rules.
> Usage rules: 1) glossary terms are law; deviations marked in delivery. 2) UI terms stay English unless ruled otherwise. 3) new terms go to the proposed list, never straight into text.

---

## 💡 Tips

- Conflicts are the gold — one word, two meanings is a rule waiting to be written.
- Keep the note column; when/why rows prevent future mistakes.

---

## ⚠️ Limitations

- Extracted from given texts; unseen vocabulary stays uncovered.
- Large termbases want dedicated tools.

---

## 🔗 Related skills

- 🌍 [Translation Workflow](../translation-workflow/README.md) — runs on the glossary this builds
- 🌐 [README Localizer](../readme-localizer/README.md) — a specialized consumer of the glossary

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
