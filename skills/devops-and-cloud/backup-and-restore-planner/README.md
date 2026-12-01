<div align="center">

# 💾 Backup and Restore Planner

**Designs a backup schedule and a tested restore checklist.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/backup-and-restore-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/backup-and-restore-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/backup-and-restore-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe the system you want to protect and how much data loss and downtime you can accept, and get a backup plan with schedule, retention, offsite storage and a tested restore checklist. It treats restores as the real goal and sets a regular restore test. A useful starting point for database backups, server backups and small-business data protection.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/backup-and-restore-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe what needs backing up, its size and how much loss and downtime you can accept. |

---

## 🧪 Example

**📨 Input**

```text
Small shop database, PostgreSQL, 50 GB. We can lose at most 1 hour of data and be down up to 4 hours. Backups can go to cloud storage.
```

**📬 Output**

```text
Goals: lose at most 1 hour of data, back online within 4 hours.
Schedule: a full backup every night at 02:00, plus continuous transaction log archiving so recovery can reach any point in time. Keep 7 daily and 4 weekly full backups.
Storage: local copy on a separate disk, plus an encrypted copy in cloud storage in another region. Keep the encryption key somewhere other than the backups.
Restore Checklist: 1) Provision a clean server. 2) Install the same PostgreSQL major version. 3) Fetch the latest full backup. 4) Replay logs up to the wanted time. 5) Start the database and run row counts on key tables. 6) Point a test copy of the app at it and check a login and an order.
Test Plan: restore to a scratch server every month and record how long it took. Alert if any backup is missing or smaller than usual.
```

---

## 💡 Tips

- Say how fast the data changes.
- Name where backups may be stored.
- Run the restore test at least once soon.

---

## ⚠️ Limitations

- It cannot test your backups for you.
- Cost estimates depend on your provider and are not included.
- Specific tool commands vary and are not covered.

---

## 🔗 Related skills

- 🪵 [Log Retention Planner](../log-retention-planner/README.md) — Plans what logs to keep, for how long, and what they cost
- 🚀 [Zero-Downtime Deploy Planner](../zero-downtime-deploy-planner/README.md) — Plans blue-green or rolling releases with checks and rollback triggers
- 🛟 [Disaster Recovery Plan Writer](../disaster-recovery-plan-writer/README.md) — Writes a recovery plan with RTO, RPO, roles and failover steps

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
