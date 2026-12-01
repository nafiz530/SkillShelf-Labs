<div align="center">

# 🌊 Infrastructure Drift Analyzer

**Explains why live infrastructure differs from code and how to reconcile it.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/infrastructure-drift-analyzer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/infrastructure-drift-analyzer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/infrastructure-drift-analyzer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a Terraform plan, a CloudFormation drift report or a description of differences, and get an explanation of why live infrastructure no longer matches code. Each difference is ranked by risk, with reconcile options to either revert to code or update code, plus a safe order of operations. It is a configuration drift analyzer for infrastructure as code teams.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/infrastructure-drift-analyzer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the plan or drift output and name your infrastructure tool. |

---

## 🧪 Example

**📨 Input**

```text
Terraform plan on production shows 2 changes:
1) aws_security_group.web - an ingress rule for port 22 from 0.0.0.0/0 exists live but not in code (plan would remove it).
2) aws_instance.app - instance_type live is t3.large, code says t3.medium (plan would change it, causing a restart).
```

**📬 Output**

```text
Drift Found: 1) SSH open to the whole internet - high risk. 2) Instance size differs - low risk, but applying it restarts the server.
Likely Causes: 1) Someone opened port 22 in the console for debugging and forgot it. 2) Someone scaled up during a slowdown without updating code.
Reconcile Options:
1) Revert to code - apply the plan so the rule is removed. If SSH is truly needed, add a narrow rule to code instead.
2) Either update code to t3.large to match, or apply the plan to go back to t3.medium.
Recommended Order: Remove the open SSH rule first. Then ask the owner why the size was raised. If it was for load, change code to t3.large and re-run plan until it shows no changes. Apply any restart in a quiet window.
Prevent Recurrence: Limit console write access, require changes through pull requests, and run a scheduled plan that alerts on drift.
```

---

## 💡 Tips

- Paste the full plan so no change is missed.
- Ask the owner before reverting a manual change.
- Schedule drift checks so differences stay small.

---

## ⚠️ Limitations

- It reasons only from the output you paste.
- It cannot tell who changed something or why.
- Provider-specific behavior may need checking in your docs.

---

## 🔗 Related skills

- 🔭 [Observability Stack Planner](../observability-stack-planner/README.md) — Plans logs, metrics and traces for a system with sensible alerts
- 🩺 [Server Health Check Explainer](../server-health-check-explainer/README.md) — Explains CPU, memory, disk and network readings in plain words
- 🐳 [Container Security Hardening Checker](../container-security-hardening-checker/README.md) — Reviews a container setup for common hardening gaps

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
