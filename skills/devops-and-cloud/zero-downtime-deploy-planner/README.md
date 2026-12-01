<div align="center">

# 🚀 Zero-Downtime Deploy Planner

**Plans blue-green or rolling releases with checks and rollback triggers.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/zero-downtime-deploy-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/zero-downtime-deploy-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/zero-downtime-deploy-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your service and the change you are releasing, and get a zero-downtime deployment plan using blue-green or rolling releases. It sets pre-checks, traffic steps, health checks, database migration order and clear rollback triggers with thresholds. Helpful for production releases, canary rollouts and planning safe database schema changes.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/zero-downtime-deploy-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the service, how many instances you run and what the release changes. |

---

## 🧪 Example

**📨 Input**

```text
Web API, 4 instances behind a load balancer. The release adds a nullable column plus code that writes it. We have error rate and latency dashboards. No downtime allowed.
```

**📬 Output**

```text
Strategy: Rolling release, one instance at a time. With 4 instances, taking one out leaves 75 percent capacity, and no second environment is needed.
Pre-Checks: old code must run with the new column present; the migration is backward compatible (nullable, no default rewrite); a rollback build is ready; capacity can handle losing one instance.
Release Steps:
1) Run the migration to add the nullable column and wait 10 minutes.
2) Deploy to instance 1; wait for health checks and 10 minutes of normal metrics.
3) Deploy to instance 2, then 3, then 4 with a 5-minute check between each.
Rollback Triggers: error rate above 2 percent for 5 minutes, p95 latency 50 percent above baseline for 10 minutes, or failing health checks. Rollback: stop the rollout, redeploy the previous build to updated instances; leave the column in place.
Risks: assumes sessions are not tied to an instance and old code ignores the new column. Remove any unused column later in a separate release. Watch error rate and latency for 1 hour after.
```

---

## 💡 Tips

- Include any database changes in the description.
- Share your current error and latency metrics.
- Rehearse the rollback at least once.

---

## ⚠️ Limitations

- It cannot see your real infrastructure or traffic.
- Thresholds are starting points and need tuning.
- Stateful systems such as sharded databases need extra planning.

---

## 🔗 Related skills

- 💾 [Backup and Restore Planner](../backup-and-restore-planner/README.md) — Designs a backup schedule and a tested restore checklist
- 🎯 [SLO and Error Budget Designer](../slo-and-error-budget-designer/README.md) — Defines service level objectives, error budgets and alert rules
- 🌿 [Git Branch Strategy Explainer](../git-branch-strategy-explainer/README.md) — Explains branching models and picks a simple one for your team size

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
