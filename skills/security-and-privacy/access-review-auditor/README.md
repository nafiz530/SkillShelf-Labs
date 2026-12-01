<div align="center">

# 🔐 Access Review Auditor

**Reviews a list of roles and permissions for least-privilege problems.**

![Category](https://img.shields.io/badge/Category-Security%20%26%20Privacy-b91c1c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/access-review-auditor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/access-review-auditor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/access-review-auditor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a list of user accounts, roles and permissions and get a least-privilege review. The skill looks for excess admin rights, stale or departed-employee accounts, unowned service accounts and separation-of-duties conflicts. You get a ranked findings table, recommended changes with trade-offs and questions for system owners. It suits periodic user access reviews and audit preparation.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/access-review-auditor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the list of accounts with their roles, permissions and status. |

---

## 🧪 Example

**📨 Input**

```text
ana, Finance, admin on billing and read on production DB
ben, intern, owner on production cloud account
cara, left company 3 months ago, still active, editor on shared docs
dev-ci, service account, admin on all projects
```

**📬 Output**

```text
Summary: 4 of 4 accounts have issues; 2 are high risk (ben, dev-ci).
Findings:
| Account | Issue | Risk | Fix |
| ben | Intern with owner rights on production | High | Reduce to read-only or a sandbox |
| dev-ci | Admin on all projects | High | Scope to the projects and actions the pipeline uses |
| cara | Departed user still active | High | Disable now, remove from docs |
| ana | Finance user with production DB read | Medium | Remove unless a task needs it |
Recommended Changes:
1. Disable cara today; low effort, no business impact.
2. Reduce ben's role; he may need a ticket process for production tasks.
3. Rework dev-ci with narrow permissions, which needs testing so deploys do not fail.
4. Ask ana's manager if the DB access is needed; if so, use time-limited access.
Questions: Who owns dev-ci? Does ana need production data for reporting?
```

---

## 💡 Tips

- Include last sign-in dates if you have them.
- Mark which accounts are services or shared.
- Use fake names if the list is sensitive.

---

## ⚠️ Limitations

- It cannot verify permissions in the real system.
- It does not know your job roles unless you tell it.
- It cannot decide what the business needs; owners must.

---

## 🔗 Related skills

- 📋 [Security Questionnaire Responder](../security-questionnaire-responder/README.md) — Drafts honest answers to vendor security questionnaires from your facts
- 🔑 [Password Hygiene Coach](../password-hygiene-coach/README.md) — Gives a simple plan for passwords, password managers and two-factor sign-in
- 🆘 [Account Recovery Checklist](../account-recovery-checklist/README.md) — Walks through securing accounts after a suspected hack or lost device

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
