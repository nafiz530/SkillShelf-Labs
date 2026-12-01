<div align="center">

# 🧪 Experiment Design Planner

**Designs an experiment with hypothesis, sample size and success rules.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/experiment-design-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/experiment-design-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/experiment-design-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe the change you want to test and get a full experiment plan. The skill writes a clear hypothesis, chooses primary and guardrail metrics, calculates the sample size for an A/B test, converts it to a test duration and sets decision rules in advance. It is useful for product, marketing, website and pricing tests.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/experiment-design-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the change to test, the baseline metric, the effect you want to detect and daily traffic. |

---

## 🧪 Example

**📨 Input**

```text
Change: shorten the checkout form from 9 fields to 5. Metric: checkout conversion, now 10%. We want to detect 12%. About 1,000 visitors a day reach checkout.
```

**📬 Output**

```text
Hypothesis: Cutting the checkout form to 5 fields raises checkout conversion from 10% to 12% or more.
Design: 50/50 random split by visitor. Primary metric: checkout conversion. Guardrails: average order value and payment error rate.
Sample Size: 95% confidence (two-sided) and 80% power. Baseline 10%, target 12%. About 3,840 visitors per group, 7,680 in total. At 1,000 a day that is about 8 days, so run 14 days to cover two full weekly cycles.
Success Rules:
- Ship if conversion is higher with p < 0.05 and guardrails are not worse.
- Do not stop early to peek and decide.
- If the result is inconclusive, keep the old form and review the data.
Risks and Assumptions: Traffic mix may change mid-test. A 2-point lift is assumed to be the smallest worthwhile effect. Visitors who return may see both versions unless assignment is saved.
```

---

## 💡 Tips

- Pick the smallest lift worth acting on, not the one you hope for.
- Name guardrail metrics before the test begins.
- Plan for at least one or two full weeks.

---

## ⚠️ Limitations

- It uses a standard formula and assumes independent visitors.
- It cannot check your tracking or randomization setup.
- Tests with many variants or tiny effects need a statistician.

---

## 🔗 Related skills

- 🗳️ [Survey Results Summarizer](../survey-results-summarizer/README.md) — Summarizes survey answers into themes, counts and cautions
- 🌳 [Metric Tree Builder](../metric-tree-builder/README.md) — Breaks a top metric into drivers so teams know what to move
- 🏷️ [CSV Column Namer](../csv-column-namer/README.md) — Suggests clean, consistent column names and fixes messy headers

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
