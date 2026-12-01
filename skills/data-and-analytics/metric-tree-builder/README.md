<div align="center">

# 🌳 Metric Tree Builder

**Breaks a top metric into drivers so teams know what to move.**

![Category](https://img.shields.io/badge/Category-Data%20%26%20Analytics-0e7490?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/metric-tree-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/metric-tree-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/metric-tree-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Name a top metric and get a driver tree that splits it into measurable parts. The skill shows the formulas, checks that the math adds up, and links each lower-level metric to a lever and a team. It helps with KPI trees, OKR planning, north star metrics and revenue, retention or growth breakdowns.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/metric-tree-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Type the top metric, your business model and any current values for the drivers. |

---

## 🧪 Example

**📨 Input**

```text
Top metric: monthly revenue for an online shop. Last month: 50,000 visitors, 2% conversion rate, 40 dollar average order value. Teams: marketing, product, merchandising.
```

**📬 Output**

```text
Top Metric: Monthly revenue in USD, calendar month. Last month 40,000.
Driver Tree:
- Revenue = Orders x Average order value (AOV)
  - Orders = Visitors x Conversion rate
    - Visitors = 50,000 (traffic from ads, search, email)
    - Conversion rate = 2%
  - AOV = 40 (items per order x price per item)
Check: 50,000 x 2% = 1,000 orders. 1,000 x 40 = 40,000.
Levers:
- Visitors: ad spend, search content, email (marketing).
- Conversion: checkout speed, product pages (product).
- AOV: bundles, free-shipping threshold (merchandising).
Assumptions: Repeat buyers are counted inside visitors. Returns and discounts are ignored. A 10% gain in any one driver raises revenue by 10%, so pick the cheapest one to move.
```

---

## 💡 Tips

- Start with one metric, not a list of goals.
- Add current numbers to see which driver has the most room.
- Review the tree with the teams that will own each leaf.

---

## ⚠️ Limitations

- It cannot confirm that drivers are independent.
- Trees simplify, so interactions between drivers are ignored.
- It does not pull live data from your tools.

---

## 🔗 Related skills

- 🧪 [Experiment Design Planner](../experiment-design-planner/README.md) — Designs an experiment with hypothesis, sample size and success rules
- 🏛️ [Data Governance Starter](../data-governance-starter/README.md) — Drafts roles, rules and access levels for managing shared data
- 📊 [Chart Title Writer](../chart-title-writer/README.md) — Writes clear, honest chart titles and captions that state the takeaway

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
