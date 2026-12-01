<div align="center">

# 🤖 Support Automation Planner

**Plans which support tasks to automate and which to keep human.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/support-automation-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/support-automation-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/support-and-sales/support-automation-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Plans which customer support tasks to automate and which to keep human. It ranks ticket categories by volume, risk and effort, then recommends a first wave of automation such as self-service, chatbots and macros. It also sets escalation rules and a short pilot with success metrics, so support teams can reduce ticket load safely.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/support-automation-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your ticket categories with monthly volumes and any rules about refunds or account access. |

---

## 🧪 Example

**📨 Input**

```text
Monthly tickets (1,000 total): password reset 400, order status 300, refund request 150, bug report 90, billing dispute 60. Channels: email and chat. We use a helpdesk with macros. Refunds over $50 need manager approval.
```

**📬 Output**

```text
Task Triage:
| Category | Volume | Risk | Decision |
| Password reset | 400 (40%) | Medium | Automate |
| Order status | 300 (30%) | Low | Automate |
| Refund request | 150 (15%) | High | Assist (collect info, human approves) |
| Bug report | 90 (9%) | Low | Assist (form plus tagging) |
| Billing dispute | 60 (6%) | High | Keep human |
Automate First: Password reset (secure self-service link with identity check) and order status (lookup by order number). Together 700 of 1,000 tickets, 70% of volume.
Keep Human: Billing disputes, and approval of refunds over $50, because they involve money and upset customers.
Escalation Rules: Hand off if the customer writes twice on the same issue, uses angry words, or the lookup fails.
Pilot Plan: 4 weeks on chat only, starting with order status. Track resolution rate, handoff rate and satisfaction. Expand if satisfaction holds.
```

---

## 💡 Tips

- Use real volume counts from your helpdesk.
- Name the tools you already own to get practical options.
- Review escalation triggers with frontline agents before launch.

---

## ⚠️ Limitations

- It cannot measure your actual deflection rate.
- It does not configure helpdesk or chatbot tools.
- Risk ratings are judgment calls you should review.

---

## 🔗 Related skills

- 📈 [Customer Health Score Designer](../customer-health-score-designer/README.md) — Designs a customer health score with inputs and weights
- 👋 [Chat Greeting Writer](../chat-greeting-writer/README.md) — Writes friendly chat greetings and quick-reply sets
- 💬 [Support Tone Softener](../support-tone-softener/README.md) — Rewrites blunt support replies to be warm and clear

---

<div align="center">

[⬅️ Back to Support & Sales skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
