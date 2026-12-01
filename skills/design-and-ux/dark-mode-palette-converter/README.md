<div align="center">

# 🌙 Dark Mode Palette Converter

**Converts a light palette to a dark one while keeping contrast.**

![Category](https://img.shields.io/badge/Category-Design%20%26%20UX-db2777?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/dark-mode-palette-converter/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/dark-mode-palette-converter/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/design-and-ux/dark-mode-palette-converter/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a light color palette and get a matching dark mode palette. It chooses a dark background and surface, off-white text, and lightened accent colors, then calculates contrast ratios so each key pair meets WCAG AA. It explains each change and lists things to check by eye, which helps with dark theme design, color tokens and accessible UI colors.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/dark-mode-palette-converter/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your light palette as named hex colors and say your contrast target. |

---

## 🧪 Example

**📨 Input**

```text
Light palette - background #FFFFFF, surface #F4F6F8, text #1B1F24, muted text #5A6472, primary #2563EB, danger #D92D20. Notes app. Target WCAG AA.
```

**📬 Output**

```text
Dark Palette: background #0E1116, surface #171B22, text #E6EAF0, muted text #9AA5B4, primary #7AA2FF, danger #FF8A80.
Contrast Check (WCAG AA needs 4.5:1 for body text)
- Text #E6EAF0 on #0E1116 = 15.7:1 pass
- Muted text #9AA5B4 on #171B22 = 6.9:1 pass
- Primary #7AA2FF on #0E1116 = 7.6:1 pass
- Danger #FF8A80 on #0E1116 = 8.3:1 pass
Changes Made
- Background is a near-black blue-gray, not pure black, so surfaces can sit one step lighter.
- Text is off-white to avoid glare; primary and danger are lightened because the original saturated tones look dim on dark.
- Surface is lighter than background, so cards still read as raised.
Watch Outs
- Check shadows, images with white backgrounds and focus rings by eye; this list only checks the six colors given.
```

---

## 💡 Tips

- Name each color by role, not just by hex.
- Include any brand color that cannot change.
- Test the result on real screens in a dark room.

---

## ⚠️ Limitations

- It checks color pairs, not full layouts or images.
- Contrast ratios do not cover every vision need.
- Brand rules may require manual adjustment.

---

## 🔗 Related skills

- 🧱 [Landing Page Layout Planner](../landing-page-layout-planner/README.md) — Plans a landing page's section order, content and calls to action
- 🗣️ [Design Critique Facilitator](../design-critique-facilitator/README.md) — Runs a structured design critique and turns comments into actions
- 🎯 [Icon Style Brief Writer](../icon-style-brief-writer/README.md) — Writes a brief for a consistent icon set, style and sizes

---

<div align="center">

[⬅️ Back to Design & UX skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
