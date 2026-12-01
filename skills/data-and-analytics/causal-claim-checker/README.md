<div align="center">

# 🧪 Causal Claim Checker

**Tests whether a data story really shows cause and effect.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/causal-claim-checker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/causal-claim-checker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/causal-claim-checker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a claim such as X caused Y plus how the data was collected, and get a structured check of whether cause and effect is supported. It looks for confounders, reverse causation, selection bias, chance and weak comparison groups, rates the evidence, and suggests experiments or analyses. Use it for correlation vs causation questions, A/B test reviews and report fact-checking.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/causal-claim-checker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the claim, how the data was collected, and any numbers such as sample size. |

---

## 🧪 Example

**📨 Input**

```text
Our app data shows users who turn on notifications have 40% higher 30-day retention. So notifications improve retention. We have 20,000 users, all observational.
```

**📬 Output**

```text
Claim: Turning on notifications causes higher 30-day retention among app users.
Evidence Level: Weak. This is observational data and users chose whether to enable notifications. The 20,000 sample is large, but size does not fix selection.
Alternative Explanations:
- Engaged users are more likely to enable notifications and to stay (confounding).
- Retention could lead to enabling, since later prompts reach only users still active (reverse timing).
- Device or sign-up source may differ between groups.
Tests to Run:
- Randomly prompt half of new users to enable notifications and compare retention.
- Compare users with similar early activity who did and did not enable them.
Safer Wording: Users who enable notifications retain 40% more, but the data cannot show that notifications cause it.
```

---

## 💡 Tips

- State whether people were randomly assigned.
- Include the comparison group if there is one.
- Ask for the cheapest test first.

---

## ⚠️ Limitations

- It cannot see your raw data, only your description.
- It cannot compute statistical significance.
- Weak evidence does not mean the claim is false.

---

## 🔗 Related skills

- 🧩 [Segment Analysis Planner](../segment-analysis-planner/README.md) — Plans how to split users or customers into useful segments
- 🧮 [Spreadsheet Error Finder](../spreadsheet-error-finder/README.md) — Finds likely errors in a pasted spreadsheet table
- 📉 [Trend Description Writer](../trend-description-writer/README.md) — Describes a trend in numbers in clear, careful words

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
