<div align="center">

# 🐧 Linux Command Finder

**Turns a plain-English task into the right Linux command with a safe example.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/linux-command-finder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/linux-command-finder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/linux-command-finder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a task in plain English and get the exact Linux command, a breakdown of each flag and a safe example you can try first. It covers everyday work such as finding files, searching text, checking disk space, managing permissions and viewing processes. It helps beginners learn the terminal without guessing or risky copy and paste.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/linux-command-finder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Type what you want to do in plain English and the folder involved. |

---

## 🧪 Example

**📨 Input**

```text
How do I find files bigger than 100 MB inside /var/log?
```

**📬 Output**

```text
Task: List files larger than 100 MB under /var/log.
Command: find /var/log -type f -size +100M
Breakdown:
- find - searches a folder and everything below it.
- /var/log - where to start.
- -type f - only regular files, not folders.
- -size +100M - bigger than 100 megabytes.
Safe Try: find /var/log -type f -size +100M -exec ls -lh {} + prints the size next to each file and changes nothing. You may need sudo to read every file. Do not delete anything until you know what the file is.
```

---

## 💡 Tips

- Mention your distribution, such as Ubuntu.
- Say if the files matter before changing them.
- Read the breakdown to learn the flags.

---

## ⚠️ Limitations

- Commands can differ between systems.
- It cannot see your files or check results.
- Complex multi-step shell scripts are out of scope.

---

## 🔗 Related skills

- 🌿 [Git Branch Strategy Explainer](../git-branch-strategy-explainer/README.md) — Explains branching models and picks a simple one for your team size
- 🚨 [Uptime Alert Message Writer](../uptime-alert-message-writer/README.md) — Writes clear incident and status messages for outages and recoveries
- 🌐 [Nginx Config Explainer](../nginx-config-explainer/README.md) — Explains an Nginx config block by block and flags mistakes

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
