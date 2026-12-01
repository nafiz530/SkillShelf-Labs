<div align="center">

# 🗳️ Survey Results Summarizer

**Summarizes survey answers into themes, counts and cautions.**

![Category](https://img.shields.io/badge/Category-Data%20%26%20Analytics-0e7490?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/survey-results-summarizer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/survey-results-summarizer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/survey-results-summarizer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your survey ratings and comments and get a clear summary with themes, counts and cautions. The skill calculates averages and top-box shares, groups open-ended answers into themes, and warns you about low response rates and bias. It suits event feedback, customer satisfaction, employee pulse and course evaluation surveys.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/survey-results-summarizer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste rating counts, open-ended comments, and how many people were invited. |

---

## 🧪 Example

**📨 Input**

```text
Rate the event 1 to 5. 32 replies out of 80 invited. 5 stars 12, 4 stars 14, 3 stars 4, 2 stars 2, 1 star 0.
Comments: Loved the demos. Room too crowded. More breaks please. Demos were great. Room was hot and crowded. Wanted more breaks. Great speakers. Demos helped me a lot.
```

**📬 Output**

```text
Response Base: 32 replies from 80 invited (40% response rate).
Rating Summary: Average 4.1 out of 5 (132 points over 32 replies). 26 of 32 (81%) gave 4 or 5. No one gave 1 star.
Top Themes (8 comments):
- Demos were valued: 3 comments. Example: 'Demos were great.'
- Room crowded or hot: 2 comments.
- Wanted more breaks: 2 comments.
- Speakers praised: 1 comment.
Cautions:
- Only 40% replied, and happy or unhappy people may reply more often.
- 8 comments is too few to size the themes reliably.
- Counts of themes are small, so treat them as signals, not proof.
```

---

## 💡 Tips

- Include the exact question wording.
- Paste all comments, not a hand-picked sample.
- Note who was invited so bias can be judged.

---

## ⚠️ Limitations

- It cannot detect fake or duplicate responses.
- Theme grouping is a judgment and may differ from yours.
- Small samples cannot support strong conclusions.

---

## 🔗 Related skills

- 🔮 [Forecast Sanity Checker](../forecast-sanity-checker/README.md) — Reviews a forecast for unrealistic assumptions and missing risks
- 🧪 [Experiment Design Planner](../experiment-design-planner/README.md) — Designs an experiment with hypothesis, sample size and success rules
- 🏛️ [Data Governance Starter](../data-governance-starter/README.md) — Drafts roles, rules and access levels for managing shared data

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
