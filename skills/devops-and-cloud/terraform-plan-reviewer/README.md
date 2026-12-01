<div align="center">

# 🛡️ Terraform Plan Reviewer

**Reads a Terraform plan and highlights destructive or risky changes.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/terraform-plan-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/terraform-plan-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/terraform-plan-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a Terraform plan and get a risk review that highlights destroyed and replaced resources, data loss risks, downtime, and security changes like open firewall rules. It explains which attribute forced a replacement and what to do before running apply. It helps with infrastructure as code review, pull request checks and avoiding accidental deletes.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/terraform-plan-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the terraform plan output and say whether it is for production. |

---

## 🧪 Example

**📨 Input**

```text
# aws_db_instance.main must be replaced
-/+ ~ identifier = "app-db" -> "app-db-main" # forces replacement
# aws_security_group_rule.ssh will be updated in-place
  ~ cidr_blocks = ["10.0.0.0/16"] -> ["0.0.0.0/0"]
# aws_s3_bucket.logs will be destroyed
Plan: 1 to add, 1 to change, 2 to destroy.
```

**📬 Output**

```text
Risk Summary
High. Plan is 1 to add, 1 to change, 2 to destroy: a database replacement (1 add, 1 destroy), a security rule change and a bucket deletion.

Destructive Changes
- aws_db_instance.main: replaced because identifier changed. The old database is destroyed, so data is lost unless a snapshot is restored into the new one.
- aws_s3_bucket.logs: destroyed. Any logs inside are gone and may be needed for audits.

Other Concerns
- aws_security_group_rule.ssh: SSH opens to 0.0.0.0/0, the whole internet. This looks like a mistake.

Before Apply
Take a database snapshot and plan data migration, or rename without replacement. Back up the logs bucket. Revert the SSH range to 10.0.0.0/16. Get a second reviewer.
```

---

## 💡 Tips

- Paste the whole plan, not just the summary.
- Say which resources hold important data.
- Use it as a second opinion, not a gate.

---

## ⚠️ Limitations

- It reads text only and cannot see your real infrastructure state.
- A truncated plan hides risks.
- It cannot guarantee a plan is safe to apply.

---

## 🔗 Related skills

- 📋 [Runbook Builder](../runbook-builder/README.md) — Writes a step-by-step operations runbook with checks and rollback steps
- ☸️ [Kubernetes Manifest Explainer](../kubernetes-manifest-explainer/README.md) — Explains manifests and flags missing limits, probes and security settings
- ⏰ [Cron Expression Explainer](../cron-expression-explainer/README.md) — Explains a cron schedule in plain English and builds one from a description

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
