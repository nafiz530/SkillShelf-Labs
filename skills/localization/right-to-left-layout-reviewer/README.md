<div align="center">

# 🪞 Right-to-Left Layout Reviewer

**Reviews a design for right-to-left language problems.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/right-to-left-layout-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/right-to-left-layout-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/right-to-left-layout-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your layout, paste markup, or share CSS and the target language, and get a right-to-left review. It separates what should mirror from what must not, covers numbers and mixed-direction text, and ends with a test plan. It supports RTL design, Arabic and Hebrew localization and bidirectional UI work.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/right-to-left-layout-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe or paste the design, markup or CSS and name the language. |

---

## 🧪 Example

**📨 Input**

```text
Target: Arabic. Mobile checkout: logo top left, back arrow pointing left, progress bar fills left to right, phone field, price SAR 49.
```

**📬 Output**

```text
Must Mirror:
- Page layout and navigation order: logo moves to the right.
- Back arrow now points right.
- Progress bar fills right to left.
Must Not Mirror:
- The logo artwork itself.
- The phone number digits, which stay left to right.
- Video or audio play icons, which follow media convention.
Text and Numbers:
- Wrap phone numbers and Latin product names in an isolated direction span.
- Use logical CSS such as margin-inline-start instead of margin-left.
Test Plan: Check checkout and payment screens with a long Arabic address, a mixed Arabic and English product name and the price 49 SAR.
```

---

## 💡 Tips

- List icons that show direction.
- Include mixed-language sample strings.
- Review forms and tables first.

---

## ⚠️ Limitations

- It cannot see screenshots, only descriptions and code.
- Some conventions differ by app and region.
- A native speaker should test the final result.

---

## 🔗 Related skills

- 🧹 [Translation Memory Cleaner](../translation-memory-cleaner/README.md) — Cleans duplicates and conflicts from a translation memory
- 🌐 [Date and Number Format Guide](../date-and-number-format-guide/README.md) — Shows how dates, numbers and currencies differ by locale
- 💬 [Emoji and Idiom Adapter](../emoji-and-idiom-adapter/README.md) — Adapts idioms and emoji so they make sense in another culture

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
