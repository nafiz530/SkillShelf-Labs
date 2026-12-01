<div align="center">

# ♿ Accessibility Checker

**Reviews a design or page description against WCAG basics.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/accessibility-checker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/accessibility-checker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/design-and-ux/accessibility-checker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a design or paste your page markup and get an accessibility review against WCAG basics. It checks color contrast, alt text, labels, keyboard focus, touch targets and more, then lists issues with severity and fixes. Useful for web, app and design review before launch.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/accessibility-checker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the design or paste the HTML, plus colors, sizes and interactions. |

---

## 🧪 Example

**📨 Input**

```text
Login form. Input placeholder text is #949494 on white, 16 px. The search button is only a magnifier icon with no text. No visible focus outline.
```

**📬 Output**

```text
Scope: Checked contrast, button labels and focus from the description. Not checked: screen reader order, zoom, motion.

Issues:
1. High, 1.4.3 Contrast: #949494 on white is 3.0:1, below 4.5:1. Use #767676 or darker (4.5:1).
2. High, 4.1.2 Name, Role, Value: The icon-only button has no accessible name. Add aria-label="Search" or visible text.
3. High, 2.4.7 Focus Visible: No focus outline. Add a clear 2 px outline with enough contrast.

Passed: 16 px text size is acceptable.

Test next: Tab through the form, try a screen reader, zoom to 200 percent, and run an automated checker.
```

---

## 💡 Tips

- Give exact hex codes and font sizes.
- Paste real markup for stronger checks.
- Test with a keyboard and screen reader.

---

## ⚠️ Limitations

- It cannot replace testing with assistive tech or users.
- Description-only reviews miss visual detail.
- It cannot confirm full WCAG conformance.

---

## 🔗 Related skills

- 💬 [UX Copy Writer](../ux-copy-writer/README.md) — Writes button, error and empty-state text that is short and clear
- 📐 [Wireframe Describer](../wireframe-describer/README.md) — Turns an idea into a screen-by-screen wireframe description
- 🧱 [Design System Starter](../design-system-starter/README.md) — Defines tokens, components and rules for a small design system

---

<div align="center">

[⬅️ Back to Design & UX skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
