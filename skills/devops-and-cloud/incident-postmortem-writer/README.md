<div align="center">

# 🚨 Incident Postmortem Writer

**Turns incident notes into a blameless postmortem with timeline and actions.**

![Category](https://img.shields.io/badge/Category-DevOps%20%26%20Cloud-0369a1?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/incident-postmortem-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/incident-postmortem-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/incident-postmortem-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your messy incident notes, chat logs or timeline and get a clean blameless postmortem. It covers impact, a timeline, the root cause and contributing factors, and action items that prevent a repeat. It is useful for outage reviews, SRE and on-call teams, and anyone who needs an incident report or root cause analysis (RCA) that is easy to share.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/incident-postmortem-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your incident notes with times, what broke and how it was fixed. |

---

## 🧪 Example

**📨 Input**

```text
14:05 deployed v2.3 (includes DB migration adding NOT NULL column).
14:12 alerts: checkout errors above 50%.
14:20 on-call paged, saw insert failures.
14:41 decided to roll back.
14:48 rolled back, checkout normal.
No staging test of the migration with real data.
```

**📬 Output**

```text
Summary
After the v2.3 deploy, checkout failed because a database migration added a required column with no default. Rolling back restored service.

Impact
Checkout errors above 50% from 14:12 to 14:48. The deploy began at 14:05, so the change was live for 43 minutes before recovery.

Timeline
- 14:05 v2.3 deployed with a migration.
- 14:12 error alerts fired.
- 14:20 on-call engineer paged and found insert failures.
- 14:41 decision made to roll back.
- 14:48 rollback done, checkout normal.

Root Cause
Trigger: the migration added a NOT NULL column without a default, so inserts failed. Contributing: not tested on staging with real data, and 21 minutes passed between the page and the rollback decision.

Action Items
1. Test migrations against production-like data before release (platform team).
2. Add a rollback-first rule when errors follow a deploy (on-call lead).
3. Alert on checkout error rate within 2 minutes (observability owner).
```

---

## 💡 Tips

- Include timestamps, even rough ones.
- Say what customers saw.
- List what you already know was not the cause.

---

## ⚠️ Limitations

- It can only use facts in your notes.
- Root cause is a hypothesis if notes are thin.
- It does not replace a team discussion of the incident.

---

## 🔗 Related skills

- ⚙️ [GitHub Actions Workflow Writer](../github-actions-workflow-writer/README.md) — Drafts a CI workflow for tests, linting and deploys from a project description
- 📋 [Runbook Builder](../runbook-builder/README.md) — Writes a step-by-step operations runbook with checks and rollback steps
- ☸️ [Kubernetes Manifest Explainer](../kubernetes-manifest-explainer/README.md) — Explains manifests and flags missing limits, probes and security settings

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
