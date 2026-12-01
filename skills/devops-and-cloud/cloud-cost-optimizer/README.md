<div align="center">

# 💰 Cloud Cost Optimizer

**Reviews a described cloud setup and proposes ranked cost-saving moves.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/cloud-cost-optimizer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/cloud-cost-optimizer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/cloud-cost-optimizer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your cloud setup, including instance sizes, prices, usage and utilization, and get ranked cost-saving moves with estimated monthly savings and the arithmetic shown. It looks for idle servers, off-hours shutdowns, oversized instances, unused storage and reserved or committed-use discounts. It is helpful for cloud bill reduction, FinOps reviews and planning budgets, and it spells out the risks of each change.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/cloud-cost-optimizer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your resources, their prices and how heavily each is used. |

---

## 🧪 Example

**📨 Input**

```text
4 VMs at $0.40 per hour each, all running 24/7. Two are dev servers only used about 10 hours a day on weekdays (22 days a month). The other two are production with average CPU around 12%. A half-size VM costs $0.20 per hour.
```

**📬 Output**

```text
Spend Drivers
4 VMs x $0.40 x 730 hours = $1,168 per month. All of it is compute, split evenly: $584 dev, $584 production.

Ranked Savings
1. Shut dev servers outside work hours. They need 10 x 22 = 220 hours, not 730. Saves 510 hours x $0.40 = $204 each, $408 total. Low effort, low risk.
2. Right-size production to the half-size VM. Saves $0.20 x 730 = $146 each, $292 total. Medium effort, some risk.
Combined savings: $700 per month, about 60% of the bill.

Assumptions
730 hours per month. The half-size VM has enough memory. 12% CPU is typical, not a rare low point.

Risks
Dev shutdown can break overnight jobs. Production resizing can hit memory or traffic peaks, so check peak CPU and memory first and resize one VM at a time.
```

---

## 💡 Tips

- Include real utilization numbers if you have them.
- Say which systems cannot have downtime.
- Start with the lowest-risk saving.

---

## ⚠️ Limitations

- It works only from what you describe, not from your real bill.
- Provider prices and discounts change over time.
- It cannot measure true utilization or test changes.

---

## 🔗 Related skills

- ☸️ [Kubernetes Manifest Explainer](../kubernetes-manifest-explainer/README.md) — Explains manifests and flags missing limits, probes and security settings
- ⏰ [Cron Expression Explainer](../cron-expression-explainer/README.md) — Explains a cron schedule in plain English and builds one from a description
- 🐚 [Shell Script Explainer](../shell-script-explainer/README.md) — Walks through a shell script line by line and flags risky commands

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
