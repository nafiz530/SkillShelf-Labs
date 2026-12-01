<div align="center">

# 📈 Customer Health Score Designer

**Designs a customer health score with inputs and weights.**

![Category](https://img.shields.io/badge/Category-Support%20%26%20Sales-ea580c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/customer-health-score-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/customer-health-score-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/support-and-sales/customer-health-score-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Designs a customer health score for a customer success team. It picks the inputs, sets weights that add to 100, defines Green, Yellow and Red bands, and shows a worked example. The result is an explainable churn risk scoring model you can build in a spreadsheet or CRM, with assumptions to test against past churn.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/customer-health-score-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your product, customer type, the data you track, and what the score should trigger. |

---

## 🧪 Example

**📨 Input**

```text
B2B project-management tool, ~400 customers, monthly plans. We track weekly active users, seats used vs bought, features used, support ticket sentiment, late payments, and whether an exec sponsor replies to emails. Want a 0-100 score and clear actions for CSMs. We have 18 months of churn data.
```

**📬 Output**

```text
Score Inputs: Active usage (weekly active users / seats), Seat adoption (seats used / seats bought), Feature breadth (features used of 8 core), Support sentiment (share of tickets rated positive), Payment (100 if on time, 0 if 2+ late), Sponsor engagement (replied in last 60 days = 100, else 0).
Weights: Active usage 30, Seat adoption 20, Feature breadth 15, Support sentiment 15, Payment 10, Sponsor engagement 10. Total 100. Usage and adoption lead because they best precede cancellation.
Thresholds: Green 70-100 (routine check-in), Yellow 40-69 (CSM outreach within 7 days), Red 0-39 (save plan and manager review).
Worked Example: usage 80 x 0.30 = 24; adoption 60 x 0.20 = 12; breadth 50 x 0.15 = 7.5; sentiment 70 x 0.15 = 10.5; payment 100 x 0.10 = 10; sponsor 40 x 0.10 = 4. Total 68, so Yellow.
Assumptions: Weights are starting guesses. Back-test on the 18 months of churn data, compare average score of churned vs retained accounts 90 days before cancel, then re-tune weights. Re-check quarterly.
```

---

## 💡 Tips

- Start with 5 to 7 inputs and add more only if they help.
- Back-test against churned customers before trusting the bands.
- Use different scores for very different customer sizes.

---

## ⚠️ Limitations

- It cannot see your data, so weights are starting points.
- It does not build the score in your CRM or spreadsheet.
- Scores can miss reasons for churn that are not in the data.

---

## 🔗 Related skills

- 🔔 [Renewal Reminder Writer](../renewal-reminder-writer/README.md) — Writes renewal reminders that are clear and respectful
- 🤖 [Support Automation Planner](../support-automation-planner/README.md) — Plans which support tasks to automate and which to keep human
- 🎫 [Ticket Summary Writer](../ticket-summary-writer/README.md) — Summarizes a long ticket thread into a short handover

---

<div align="center">

[⬅️ Back to Support & Sales skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
