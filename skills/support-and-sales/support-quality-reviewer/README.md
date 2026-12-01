<div align="center">

# 🔍 Support Quality Reviewer

**Scores support tickets against a rubric and gives coaching notes.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/support-quality-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/support-quality-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/support-and-sales/support-quality-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a support ticket and your rubric and get scores for each criterion with evidence, plus coaching notes the agent can use. It checks the total, highlights strengths and lists any assumptions made. It is a customer support quality assurance (QA) review and agent coaching helper for team leads.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/support-quality-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the ticket conversation and your scoring rubric with the scale. |

---

## 🧪 Example

**📨 Input**

```text
Rubric: Accuracy, Tone, Clarity, Resolution (1-5 each).
Customer: I was charged twice for my order.
Agent: Hi Sam, sorry about that! Payments sometimes take a few days to settle, and the extra charge may be a hold. Please wait a bit and let us know if it is still there.
```

**📬 Output**

```text
Scores:
| Criterion | Score | Evidence |
|---|---|---|
| Accuracy | 4 | Holds are a common cause, but nothing was verified in the account |
| Tone | 5 | Warm, apologized, used the name |
| Clarity | 3 | "A bit" gives no timeframe |
| Resolution | 2 | No check of the order, no next step owned by the agent |
Total: 14 / 20 (70%).
Strengths: Friendly opening and a quick apology.
Coaching Notes: 1) Check the account before explaining. 2) Give a timeframe, such as "holds usually clear within 3 business days". 3) Own the follow-up: "I will check again on Friday and email you."
Assumptions: Policy on holds was not provided, so accuracy is judged on common practice. Only this one ticket was reviewed.
```

---

## 💡 Tips

- Share the policy the agent must follow.
- Use the same rubric every time.
- Review several tickets before judging a pattern.

---

## ⚠️ Limitations

- It cannot see account data the agent saw.
- Scoring has some subjectivity.
- It should not be used as the only input for performance decisions.

---

## 🔗 Related skills

- 📈 [Upsell Email Writer](../upsell-email-writer/README.md) — Writes a helpful upgrade email that respects the customer
- 🗺️ [Customer Onboarding Plan Builder](../customer-onboarding-plan-builder/README.md) — Builds an onboarding plan with milestones and check-ins
- 👋 [Welcome Email Writer](../welcome-email-writer/README.md) — Writes a friendly welcome email that guides new customers

---

<div align="center">

[⬅️ Back to Support & Sales skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
