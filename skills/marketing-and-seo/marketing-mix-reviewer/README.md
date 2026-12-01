<div align="center">

# 📊 Marketing Mix Reviewer

**Reviews channel spend and results and suggests a rebalance.**

![Category](https://img.shields.io/badge/Category-Marketing%20%26%20SEO-d946ef?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/marketing-mix-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/marketing-mix-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/marketing-and-seo/marketing-mix-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your spend and results by channel and get a clear scorecard with cost per customer or lead for each one. It points out which channels look efficient or weak, then suggests a small budget rebalance with a test plan. It is a marketing mix review and budget allocation helper that also lists the assumptions, such as attribution and diminishing returns.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/marketing-mix-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste spend and results per channel for one period, plus your goal and how results are attributed. |

---

## 🧪 Example

**📨 Input**

```text
Monthly, spend and new customers by channel:
Search 6000, 150 customers. Social 4000, 50. Email 1000, 40. Influencer 3000, 30.
Goal is a lower overall cost per customer. Customers are first purchases, last-click attribution.
```

**📬 Output**

```text
Channel Scorecard (spend divided by customers):
| Channel | Spend | Customers | Cost per customer |
| Search | 6,000 | 150 | 40.00 |
| Social | 4,000 | 50 | 80.00 |
| Email | 1,000 | 40 | 25.00 |
| Influencer | 3,000 | 30 | 100.00 |
| Total | 14,000 | 270 | 51.85 |
Findings: Email and Search beat the blended 51.85. Influencer costs almost twice the blend. Social is above blend but may feed other channels.
Rebalance Proposal: Move 1,000 from Influencer, 500 to Search and 500 to Email. Upper bound gain is 500/40 + 500/25 - 1000/100 = 22.5 customers. Test for 6 weeks and stop if cost per customer in either channel rises above 55.
Assumptions and Risks: Last-click undercounts Social and Influencer. Email is limited by list size and will saturate. Costs rarely stay flat as spend grows, so the real gain is lower.
```

---

## 💡 Tips

- Use at least one full month of data per channel.
- Say which channels are fixed contracts.
- Run the proposed test before moving bigger budgets.

---

## ⚠️ Limitations

- It cannot verify your tracking or attribution.
- It cannot model true diminishing returns from one period.
- It ignores brand effects that are hard to measure.

---

## 🔗 Related skills

- 📣 [Webinar Promotion Planner](../webinar-promotion-planner/README.md) — Plans a promotion schedule and messages for a webinar
- 📣 [Call to Action Writer](../call-to-action-writer/README.md) — Writes short calls to action in several styles and tests them
- 💬 [Review Response Writer](../review-response-writer/README.md) — Writes calm, helpful replies to positive and negative reviews

---

<div align="center">

[⬅️ Back to Marketing & SEO skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
