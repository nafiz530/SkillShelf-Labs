<div align="center">

# ⏪ Release Rollback Planner

**Plans a safe rollback with triggers, steps and checks.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/release-rollback-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/release-rollback-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/release-rollback-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your release and get a rollback plan that can be followed during an incident. It sets measurable triggers, writes ordered rollback steps for your deploy method, adds health checks to confirm recovery, and warns about database migrations and data changes that a rollback cannot undo. It is a release rollback and deployment safety planner for teams.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/release-rollback-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the release, how it deploys, what changed and who is on call. |

---

## 🧪 Example

**📨 Input**

```text
Releasing orders-api v2.4 (rolling back target v2.3) on Kubernetes. Includes a migration adding a nullable column discount_code. Normal error rate is under 0.5%. On call is Sam.
```

**📬 Output**

```text
Triggers: Roll back if 5xx rate stays above 2% for 5 minutes, p95 latency doubles for 10 minutes, or checkout success drops below its usual level. Watch for 30 minutes after full rollout.
Rollback Steps:
1. Announce the rollback in the release channel and pause further deploys.
2. Run kubectl rollout undo deployment/orders-api.
3. Run kubectl rollout status deployment/orders-api and wait for success.
4. Leave the discount_code column in place; do not run a down migration.
5. Record the time, trigger and version in the incident log.
Checks: Pods all Ready, version label shows v2.3, 5xx rate back under 0.5% within 10 minutes, one test order completes.
Data Risks: Orders created on v2.4 may have discount_code filled; v2.3 ignores it, so nothing is lost. Confirm v2.3 does not select the column by name.
```

---

## 💡 Tips

- Mention database migrations early.
- Agree on triggers before the deploy, not during.
- Rehearse the plan in staging.

---

## ⚠️ Limitations

- It cannot see your pipeline or run commands.
- Complex data migrations need human review.
- Commands depend on tools you have not named, so check them.

---

## 🔗 Related skills

- 🐳 [Container Security Hardening Checker](../container-security-hardening-checker/README.md) — Reviews a container setup for common hardening gaps
- 🔭 [Observability Stack Planner](../observability-stack-planner/README.md) — Plans logs, metrics and traces for a system with sensible alerts
- 🩺 [Server Health Check Explainer](../server-health-check-explainer/README.md) — Explains CPU, memory, disk and network readings in plain words

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
