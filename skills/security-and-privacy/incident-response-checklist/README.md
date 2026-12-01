<div align="center">

# 🚨 Incident Response Checklist

**Builds a calm first-hour checklist for a suspected security incident.**

![Category](https://img.shields.io/badge/Category-Security%20%26%20Privacy-b91c1c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/incident-response-checklist/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/incident-response-checklist/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/incident-response-checklist/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a suspected hack, malware infection, phishing compromise or data exposure and get a calm, step-by-step incident response checklist for the first hour. It covers containment, evidence preservation, scoping and who to notify. It is a practical first-response plan for small teams and individuals.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/incident-response-checklist/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe what you saw, when it started and which systems or accounts are involved. |

---

## 🧪 Example

**📨 Input**

```text
We run a small online shop with 5 staff. A customer reported orders she did not place, and the admin account showed a login from another country last night.
```

**📬 Output**

```text
First 15 Minutes:
1. Disable or lock the admin account that logged in from abroad.
2. Reset passwords for all admin users and turn on 2-step sign-in.
3. Sign out all active sessions and revoke API keys.
Minutes 15-60:
- Save the login history, order list and screenshots with times.
- List every admin user and check for ones you do not recognize.
- Review recent changes to payout details, emails and settings.
Do Not Do: Delete logs, issue mass refunds before checking, or accuse a staff member without evidence.
Who To Tell: The shop owner, your hosting platform's support, your payment provider, and an adviser on customer-notification rules.
```

---

## 💡 Tips

- Write timestamps for everything as you go.
- Assign one person to lead and one to take notes.
- Do not discuss details on the possibly compromised channel.

---

## ⚠️ Limitations

- It cannot see your systems or confirm the cause.
- Legal notification rules vary by place and need a professional.
- It is a first-hour plan, not a full investigation.

---

## 🔗 Related skills

- 🕵️ [Secrets Leak Spotter](../secrets-leak-spotter/README.md) — Finds keys, tokens and passwords in pasted text and explains how to rotate them
- 🗺️ [Threat Model Sketcher](../threat-model-sketcher/README.md) — Maps assets, entry points and threats for a system using a simple STRIDE pass
- 🔐 [Access Review Auditor](../access-review-auditor/README.md) — Reviews a list of roles and permissions for least-privilege problems

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
