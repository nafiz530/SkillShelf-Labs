<div align="center">

# 🪵 Log Retention Planner

**Plans what logs to keep, for how long, and what they cost.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/log-retention-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/log-retention-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/log-retention-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give your log types and daily volume and get a retention plan that says what to keep, for how long and where, with a clear monthly cost estimate. It separates hot searchable storage from cheaper archive storage and suggests ways to cut log costs. Helpful for observability budgets, log rotation policies and storage planning.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/log-retention-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** List your log types, daily volume in GB and any rules on how long to keep them. |

---

## 🧪 Example

**📨 Input**

```text
App logs 20 GB per day. We want 1 year of history but only search the last 2 weeks. Hot storage costs 0.10 dollars per GB-month, archive 0.01 dollars per GB-month.
```

**📬 Output**

```text
Log Groups: Application logs - 14 days hot (searchable), then archive until day 365.
Cost Estimate:
- Hot: 20 GB x 14 days = 280 GB x 0.10 = 28.00 dollars per month.
- Archive: 20 GB x 351 days = 7,020 GB x 0.01 = 70.20 dollars per month.
- Total: about 98.20 dollars per month.
Savings: Compress before archiving; drop debug-level lines after 3 days; sample health-check logs. Archive is cheap, so volume cuts matter most in hot storage.
Assumptions: steady 20 GB per day, volume measured before compression, prices as given, no retrieval fees. Retention rules for audit or privacy were not given; confirm them before deleting anything.
```

---

## 💡 Tips

- Give your real prices if you know them.
- Say which logs you search often.
- Mention privacy rules that apply to your data.

---

## ⚠️ Limitations

- Cost figures are estimates from the numbers you give.
- It does not know legal requirements for your industry.
- Volume changes will change the result.

---

## 🔗 Related skills

- 🌐 [Nginx Config Explainer](../nginx-config-explainer/README.md) — Explains an Nginx config block by block and flags mistakes
- 💾 [Backup and Restore Planner](../backup-and-restore-planner/README.md) — Designs a backup schedule and a tested restore checklist
- 🎯 [SLO and Error Budget Designer](../slo-and-error-budget-designer/README.md) — Defines service level objectives, error budgets and alert rules

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
