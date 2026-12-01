<div align="center">

# 📱 Responsive Layout Planner

**Plans how a layout adapts across phone, tablet and desktop.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/responsive-layout-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/responsive-layout-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/design-and-ux/responsive-layout-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a page or dashboard and get a responsive layout plan for phone, tablet and desktop. It chooses breakpoints, sets column counts and component order for each size and writes rules for sidebars, cards, charts and tables. It also lists assumptions and test checks, which supports mobile-first design, responsive web design and handoff to developers.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/responsive-layout-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the page, its components, device mix and any grid or framework. |

---

## 🧪 Example

**📨 Input**

```text
Analytics dashboard. Components - sidebar navigation, four KPI cards, line chart, wide data table with 8 columns. Most users are on laptops but managers check on phones. Using a 12-column grid.
```

**📬 Output**

```text
Breakpoints
Phone under 640 px, tablet 640 to 1023 px, desktop 1024 px and up.
Layout Plan
- Phone - 1 column; order KPI cards, chart, table.
- Tablet - 2 columns for KPI cards, chart full width, table below.
- Desktop - sidebar 2 columns, content 10 columns, KPI cards 4 across (3 columns each).
Component Rules
- Sidebar collapses into a menu button on phone and tablet.
- KPI cards stack on phone; 2 by 2 on tablet.
- Chart keeps a 16:9 ratio and hides minor gridlines on phone.
- Table scrolls sideways on phone with the first column fixed, or shows the 3 most important columns.
Assumptions
Managers need KPIs and the chart most on phones; touch targets are at least 44 px.
Test Checks
Rotate a phone, test 320 px width, long labels, and 200 percent browser zoom.
```

---

## 💡 Tips

- Rank components by priority on mobile.
- Include your longest content, such as wide tables.
- Mention the framework so breakpoints match.

---

## ⚠️ Limitations

- It cannot render or test real devices.
- Breakpoints are suggestions and may need tuning.
- It does not produce code or visual mockups.

---

## 🔗 Related skills

- 🗣️ [Design Critique Facilitator](../design-critique-facilitator/README.md) — Runs a structured design critique and turns comments into actions
- 🎯 [Icon Style Brief Writer](../icon-style-brief-writer/README.md) — Writes a brief for a consistent icon set, style and sizes
- 🌙 [Dark Mode Palette Converter](../dark-mode-palette-converter/README.md) — Converts a light palette to a dark one while keeping contrast

---

<div align="center">

[⬅️ Back to Design & UX skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
