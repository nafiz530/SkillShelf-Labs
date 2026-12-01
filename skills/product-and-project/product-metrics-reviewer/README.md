<div align="center">

# 📊 Product Metrics Reviewer

**Reviews a metrics snapshot and highlights what changed and why it matters.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/product-metrics-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/product-metrics-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/product-metrics-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a metrics snapshot for two periods and get a clear review of what changed, how big the change is, and why it might matter. It calculates differences, separates real signals from noise, and proposes likely causes with concrete next checks. It is a KPI and product analytics summary helper for product managers and founders.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/product-metrics-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste metric names with values for both periods, plus any recent releases. |

---

## 🧪 Example

**📨 Input**

```text
Last week vs this week:
Signups 1,200 -> 1,080
Activation rate 40% -> 46%
Week-4 retention 22% -> 21%
A new paid ad campaign ended two weeks ago.
```

**📬 Output**

```text
What Changed:
- Signups: 1,200 -> 1,080 (-120, -10%)
- Activation: 40% -> 46% (+6 points). Activated users: 480 -> about 497 (+3.5%)
- Week-4 retention: 22% -> 21% (-1 point, within normal noise unless cohorts are small)
Why It Matters: Fewer signups but more of them activate, so total activated users are roughly flat. Retention is stable, so quality did not clearly drop.
Likely Causes (unconfirmed): The ended ad campaign brought lower-intent signups that left; remaining traffic is more engaged.
Next Checks: 1) Activation by traffic source. 2) Signups by source before and after the campaign ended. 3) Retention cohort sizes to see if -1 point is real.
```

---

## 💡 Tips

- Give the same metrics for both periods.
- Mention launches and campaigns in the window.
- Include sample sizes when you have them.

---

## ⚠️ Limitations

- It only sees the numbers you paste.
- It cannot run statistical tests on raw data.
- Causes are guesses until you check them.

---

## 🔗 Related skills

- 🐞 [Bug Report Template Writer](../bug-report-template-writer/README.md) — Writes a bug report template that gets useful reports
- 🎯 [Sprint Goal Writer](../sprint-goal-writer/README.md) — Writes a single clear sprint goal from the backlog
- 🧪 [Beta Feedback Analyzer](../beta-feedback-analyzer/README.md) — Sorts beta feedback into themes, severity and next steps

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
