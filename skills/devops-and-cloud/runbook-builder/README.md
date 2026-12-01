<div align="center">

# 📋 Runbook Builder

**Writes a step-by-step operations runbook with checks and rollback steps.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/runbook-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/runbook-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/runbook-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a task or a known failure and get a clear operations runbook with prerequisites, numbered steps, verification checks and rollback or escalation instructions. It helps with on-call procedures, deployment steps, restart routines and incident response playbooks. A good runbook lets someone who did not build the system fix it safely.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/runbook-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the task or failure, the system involved and the commands you use today. |

---

## 🧪 Example

**📨 Input**

```text
Runbook: restart the background worker service (systemd unit named worker) when the job queue stops draining. Linux server, run by on-call engineers.
```

**📬 Output**

```text
Purpose
Use when the job queue grows and the worker service is stuck or not processing.

Before You Start
You need SSH access and sudo. Check queue size and note it. Make sure no deploy is in progress.

Steps
1. Check state: systemctl status worker. Expect "active" or "failed".
2. Read recent logs: journalctl -u worker -n 50. Note any repeated error.
3. Restart: sudo systemctl restart worker. Expect no error output.
4. Wait 30 seconds, then run systemctl status worker. Expect "active (running)".

Verify
Queue size should start dropping within 2 minutes. No new errors in the logs.

Rollback
A restart has no undo. If the worker fails to start or the queue keeps growing, stop and escalate to the service owner with the log output.
```

---

## 💡 Tips

- Paste the commands you really run.
- Say who the reader is and what access they have.
- Test the runbook once with someone new.

---

## ⚠️ Limitations

- It cannot verify commands work in your environment.
- It does not know your internal tools unless you say.
- Runbooks go stale, so review them after changes.

---

## 🔗 Related skills

- 🚨 [Incident Postmortem Writer](../incident-postmortem-writer/README.md) — Turns incident notes into a blameless postmortem with timeline and actions
- 🛡️ [Terraform Plan Reviewer](../terraform-plan-reviewer/README.md) — Reads a Terraform plan and highlights destructive or risky changes
- 💰 [Cloud Cost Optimizer](../cloud-cost-optimizer/README.md) — Reviews a described cloud setup and proposes ranked cost-saving moves

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
