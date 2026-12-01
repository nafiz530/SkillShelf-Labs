<div align="center">

# 🚨 Uptime Alert Message Writer

**Writes clear incident and status messages for outages and recoveries.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/uptime-alert-message-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/uptime-alert-message-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/uptime-alert-message-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give the details of an outage and get a clear status message ready to post to customers or the team. It writes the first alert, progress updates and the final resolved notice with the right tone for a status page, email or chat. Good for uptime alerts, incident communication and downtime notices.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/uptime-alert-message-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Type what is down, since when, who is affected and the current status. |

---

## 🧪 Example

**📨 Input**

```text
Checkout is throwing errors for some customers since 14:10 UTC. We do not know the cause yet. Post to customers. Next update in 30 min.
```

**📬 Output**

```text
Headline: Investigating - Some customers cannot complete checkout
Message: Since about 14:10 UTC, some customers see an error when paying at checkout. We are investigating the cause. Browsing and your account are working normally. If your payment fails, please do not retry repeatedly; try again later today. We are sorry for the trouble.
Next Update: 14:55 UTC, or sooner if we have news.
Internal Note: Cause unknown, so the message makes no promises about the fix time. Send the resolved message to the same channel.
```

---

## 💡 Tips

- Say who will read it, customers or engineers.
- Give the real next update time.
- Ask for the resolved message once it is fixed.

---

## ⚠️ Limitations

- It cannot verify facts about your incident.
- It does not post to your status page.
- Legal or contractual notices need human review.

---

## 🔗 Related skills

- 🐧 [Linux Command Finder](../linux-command-finder/README.md) — Turns a plain-English task into the right Linux command with a safe example
- 🐳 [Docker Compose Builder](../docker-compose-builder/README.md) — Builds a docker-compose file for a described multi-service app
- 🪵 [Log Retention Planner](../log-retention-planner/README.md) — Plans what logs to keep, for how long, and what they cost

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
