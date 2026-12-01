<div align="center">

# 🎨 HTML and CSS Fixer

**Finds why a page looks wrong and gives the smallest HTML or CSS fix.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/html-and-css-fixer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/html-and-css-fixer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/html-and-css-fixer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your HTML and CSS and describe what looks wrong, and get the smallest fix with a reason. It helps with common problems such as centering, spacing, overflow, wrong colors, broken flexbox or grid and elements that will not line up. The result shows only the lines that change, so you learn what caused the bug.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/html-and-css-fixer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the HTML and CSS, then say what you see and what you expected. |

---

## 🧪 Example

**📨 Input**

```text
I want .box centered but it hugs the left side.
.box { margin: 0 auto; background: lightblue; height: 100px; }
<div class="box">Hello</div>
```

**📬 Output**

```text
Problem: You expect .box to sit in the horizontal center, but it spans the full width and the text starts at the left.
Cause: A block element with margin auto only centers when it has a width smaller than its parent. Here the width is auto, so it fills the whole row.
Fix:
Before: .box { margin: 0 auto; background: lightblue; height: 100px; }
After: .box { margin: 0 auto; width: 300px; background: lightblue; height: 100px; }
Why It Works: With a fixed width, the browser splits the leftover space equally on the left and right margins. Use max-width: 300px if you want it to shrink on small phones.
```

---

## 💡 Tips

- Include both the HTML and the CSS.
- Say how wide the browser window is if it breaks on mobile.
- Try the fix in browser dev tools before editing your file.

---

## ⚠️ Limitations

- It cannot see the rendered page, only the code you paste.
- Problems caused by other files or scripts may be missed.
- Older browser quirks are not always covered.

---

## 🔗 Related skills

- 💡 [Beginner Project Idea Generator](../beginner-project-idea-generator/README.md) — Suggests small, finishable coding projects matched to your skills and interests
- 🧾 [JSON Formatter and Explainer](../json-formatter-and-explainer/README.md) — Cleans up messy JSON, explains each field and spots syntax errors
- 🗄️ [Database Schema Designer](../database-schema-designer/README.md) — Turns app requirements into tables, keys, relations and indexes

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
