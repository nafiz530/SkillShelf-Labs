<div align="center">

# 🎫 Ticket Triage Classifier

**Sorts support tickets by type, urgency and owner.**

![Category](https://img.shields.io/badge/Category-Support%20%26%20Sales-ea580c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/ticket-triage-classifier/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/ticket-triage-classifier/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/support-and-sales/ticket-triage-classifier/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste support tickets and get each one classified by type, urgency and the team who should own it, with a short reason. It sorts the queue so urgent problems come first and flags anything that needs human escalation. Useful for help desk triage, customer service queues, ticket routing, SLA prioritization and small support teams.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/ticket-triage-classifier/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the tickets, and add your categories, teams and urgency rules if you have them. |

---

## 🧪 Example

**📨 Input**

```text
1. I was charged twice for my plan this month!
2. How do I export my data to CSV?
3. App crashes every time I open reports. Whole team is blocked.
4. Would be great to have a dark theme.
```

**📬 Output**

```text
Triage Table:
| # | Type | Urgency | Owner | Reason |
|---|---|---|---|---|
| 3 | Bug | High | Engineering | Whole team blocked |
| 1 | Billing | High | Billing | Double charge |
| 2 | How-to | Low | Support | Export steps |
| 4 | Feature request | Low | Product | Theme idea |
Escalate Now: Ticket 3 (team blocked by crash) and ticket 1 (payment error, needs a refund check).
Assumptions: Used default categories and default urgency rules since none were given.
```

---

## 💡 Tips

- Share your own category and team names.
- Include customer plan level if it affects urgency.
- Paste tickets in a numbered list.

---

## ⚠️ Limitations

- It cannot see account history or past tickets.
- Short or vague tickets may be misclassified.
- It does not assign tickets in your help desk tool.

---

## 🔗 Related skills

- 🙏 [Apology Message Writer](../apology-message-writer/README.md) — Writes sincere apologies that own the issue and state the fix
- 📧 [Sales Email Sequence Writer](../sales-email-sequence-writer/README.md) — Writes a respectful multi-step sales sequence with clear asks
- 🥋 [Objection Handling Coach](../objection-handling-coach/README.md) — Prepares honest responses to common buyer objections

---

<div align="center">

[⬅️ Back to Support & Sales skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
