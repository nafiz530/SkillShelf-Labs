<div align="center">

# ⏰ Cron Expression Explainer

**Explains a cron schedule in plain English and builds one from a description.**

![Category](https://img.shields.io/badge/Category-DevOps%20%26%20Cloud-0369a1?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/cron-expression-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/cron-expression-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/cron-expression-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a cron expression and get a plain-English explanation, or describe a schedule and get the matching cron expression. It breaks the five cron fields down one by one, which helps with crontab entries, scheduled jobs and task automation. It also warns about common traps such as timezones, daylight saving and day-of-week numbering.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/cron-expression-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste a cron expression, or describe when you want a job to run. |

---

## 🧪 Example

**📨 Input**

```text
30 2 * * 1-5
```

**📬 Output**

```text
Plain English
Runs at 2:30 AM every Monday to Friday.

Field Breakdown
| Field | Value | Meaning |
| Minute | 30 | at minute 30 |
| Hour | 2 | at 02:00 hour |
| Day of month | * | every day |
| Month | * | every month |
| Day of week | 1-5 | Monday to Friday |

Watch Out
Cron uses the server's timezone, so 2:30 may not be your local time. In timezones with daylight saving, a time near 2 AM can be skipped or run twice on change days. Consider a different hour or UTC.
```

---

## 💡 Tips

- Say which timezone your server uses.
- Mention if you use Quartz, Kubernetes or standard Linux cron.
- Test a new schedule with a one-minute interval first.

---

## ⚠️ Limitations

- Different cron systems have slightly different syntax.
- It cannot see your server's clock or timezone.
- It does not run or install the job.

---

## 🔗 Related skills

- 💰 [Cloud Cost Optimizer](../cloud-cost-optimizer/README.md) — Reviews a described cloud setup and proposes ranked cost-saving moves
- 🔐 [Env File Template Generator](../env-file-template-generator/README.md) — Creates a safe .env.example with comments from the variables your code reads
- 🐳 [Dockerfile Reviewer](../dockerfile-reviewer/README.md) — Reviews a Dockerfile for size, caching, security and build-order problems

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
