<div align="center">

# 🛟 Disaster Recovery Plan Writer

**Writes a recovery plan with RTO, RPO, roles and failover steps.**

![Category](https://img.shields.io/badge/Category-DevOps%20%26%20Cloud-0369a1?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/disaster-recovery-plan-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/disaster-recovery-plan-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/disaster-recovery-plan-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your critical system and how much downtime and data loss you can accept, and get a disaster recovery plan. It sets RTO and RPO, assigns roles, writes numbered failover steps with checks, adds a communication plan and a testing schedule. A starting document for business continuity, cloud failover and incident preparedness.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/disaster-recovery-plan-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the system, where it runs and your downtime and data loss limits. |

---

## 🧪 Example

**📨 Input**

```text
Order system: web app, database and payment link, hosted in one cloud region. We can be down 4 hours and lose 15 minutes of data. Replica database in a second region.
```

**📬 Output**

```text
Scope and Targets: order system (web, database, payment link). Scenario: loss of the primary region. RTO 4 hours, RPO 15 minutes; the replica must lag by less than 15 minutes.
Roles: Incident lead decides on failover. Database owner promotes the replica. App owner starts the app in region 2. Communications lead updates customers.
Recovery Steps:
1) Incident lead confirms the region is down and declares a disaster. Check: status page of the provider and own monitoring agree.
2) Database owner checks replica lag and records the last data time. Check: lag under 15 minutes.
3) Promote the replica. Check: it accepts writes.
4) App owner starts app servers in region 2 pointing to the new database. Check: health endpoint passes.
5) Switch DNS to region 2. Check: a test order completes.
6) Confirm the payment link with a small test.
Communication: notify the team at declaration and customers within 30 minutes, then hourly. Failback only after the primary region is stable for 24 hours.
Testing: run a failover drill every quarter and time it. Assumptions: replica already exists; gaps: payment provider failover is not documented.
```

---

## 💡 Tips

- List the dependencies such as DNS and payments.
- Use roles instead of names in the plan.
- Print the plan so it is available offline.

---

## ⚠️ Limitations

- It cannot confirm the plan works without a real drill.
- It does not know your internal contacts or contracts.
- Regulated industries need expert review.

---

## 🔗 Related skills

- 🎯 [SLO and Error Budget Designer](../slo-and-error-budget-designer/README.md) — Defines service level objectives, error budgets and alert rules
- 🌿 [Git Branch Strategy Explainer](../git-branch-strategy-explainer/README.md) — Explains branching models and picks a simple one for your team size
- 🚨 [Uptime Alert Message Writer](../uptime-alert-message-writer/README.md) — Writes clear incident and status messages for outages and recoveries

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
