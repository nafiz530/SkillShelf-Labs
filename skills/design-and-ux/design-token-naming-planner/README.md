<div align="center">

# 🏷️ Design Token Naming Planner

**Plans a consistent naming system for design tokens.**

![Category](https://img.shields.io/badge/Category-Design%20%26%20UX-db2777?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/design-token-naming-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/design-token-naming-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/design-and-ux/design-token-naming-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give it your current color, spacing or type tokens and get a complete naming plan. It sets tiers (primitive, semantic, component), a pattern with one separator and casing, examples with theme overrides, and a step-by-step migration from old names. It suits design systems, theming, dark mode and cross-team consistency work.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/design-token-naming-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** List current token names or values, platforms, themes and teams involved. |

---

## 🧪 Example

**📨 Input**

```text
Web app with light and dark mode. Brand blue #2457D6. Spacing uses a 4px grid. Team A calls the blue blue-main, team B calls it primaryBlue. We want one system.
```

**📬 Output**

```text
Assumptions: Web only, 2 themes, tokens stored as JSON and exported to CSS variables, 2 teams.
Naming Pattern: lowercase, dot-separated. Primitive tokens hold raw values (color.blue.600). Semantic tokens say purpose and may only reference primitives (color.action.primary). Component tokens (button.bg) may reference semantic tokens only.
Token Examples:
| Name | Value | Tier |
| color.blue.600 | #2457D6 | primitive |
| color.action.primary (light) | {color.blue.600} | semantic |
| color.action.primary (dark) | {color.blue.400} | semantic |
| space.1 / space.2 / space.4 | 4px / 8px / 16px | primitive |
Migration Plan: 1) Add primitives. 2) Map blue-main and primaryBlue to color.action.primary. 3) Keep old names as deprecated aliases for one release. 4) Remove aliases and block them in lint.
```

---

## 💡 Tips

- Paste real current names, even messy ones.
- Say which tool exports your tokens.
- Start with colors and spacing before type.

---

## ⚠️ Limitations

- It cannot read your design files or code.
- Value scales such as blue 400 are examples to adjust.
- Tool-specific export syntax may need changes.

---

## 🔗 Related skills

- 📭 [Empty State Designer](../empty-state-designer/README.md) — Designs helpful empty screens with copy and actions
- 🚀 [Onboarding Flow Designer](../onboarding-flow-designer/README.md) — Designs a first-run flow that gets users to value fast
- 🖼️ [Moodboard Brief Writer](../moodboard-brief-writer/README.md) — Writes a brief to build a moodboard with a clear direction

---

<div align="center">

[⬅️ Back to Design & UX skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
