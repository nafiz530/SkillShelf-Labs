<div align="center">

# 🎯 SLO and Error Budget Designer

**Defines service level objectives, error budgets and alert rules.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/slo-and-error-budget-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/slo-and-error-budget-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/slo-and-error-budget-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your service and get service level objectives (SLOs), measurable indicators (SLIs), an error budget and burn-rate alert rules. It shows the math behind every number and a policy for what to do when the budget runs out. A solid fit for SRE teams, uptime targets and alert design that cuts noisy pages.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/slo-and-error-budget-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the service, the key user action and the uptime or latency you aim for. |

---

## 🧪 Example

**📨 Input**

```text
Checkout API for an online shop. Users must be able to pay. Last quarter had two short outages. We use Prometheus. We want a 99.9 percent target.
```

**📬 Output**

```text
SLIs: 1) Availability = successful checkout requests divided by all valid requests (success = not a 5xx). 2) Latency = share of checkouts completed in under 800 ms.
SLO Targets: availability 99.9 percent over a rolling 30 days; latency 95 percent under 800 ms. A payment failure costs a sale, so availability is the main goal.
Error Budget: 30 days = 43,200 minutes; 0.1 percent = 43.2 minutes of full outage, or 1 failed request in 1,000.
Alert Rules:
- Page: burn rate above 14.4 over 1 hour (spends 2 percent of budget in 1 hour: 14.4 x 1 / 720 = 0.02).
- Page: burn rate above 6 over 6 hours (spends 5 percent of the budget).
- Ticket: burn rate above 1 over 3 days.
Budget Policy: if more than 100 percent of the budget is spent, pause feature releases to this service until reliability work is done.
Assumptions: traffic is steady and health checks are excluded from the SLI. Review the targets after one month of data.
```

---

## 💡 Tips

- Share your last quarter of incidents.
- Start with fewer SLOs and add more later.
- Review the targets every quarter.

---

## ⚠️ Limitations

- It cannot read your metrics, so queries are not tested.
- Targets are suggestions that need real data to tune.
- Multi-service dependency chains are only roughly covered.

---

## 🔗 Related skills

- 🚀 [Zero-Downtime Deploy Planner](../zero-downtime-deploy-planner/README.md) — Plans blue-green or rolling releases with checks and rollback triggers
- 🛟 [Disaster Recovery Plan Writer](../disaster-recovery-plan-writer/README.md) — Writes a recovery plan with RTO, RPO, roles and failover steps
- 🐧 [Linux Command Finder](../linux-command-finder/README.md) — Turns a plain-English task into the right Linux command with a safe example

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
