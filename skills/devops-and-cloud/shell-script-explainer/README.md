<div align="center">

# 🐚 Shell Script Explainer

**Walks through a shell script line by line and flags risky commands.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/shell-script-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/shell-script-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/shell-script-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a bash or shell script and get a plain-English, line-by-line explanation of what it does. It also flags risky commands such as rm -rf, unquoted variables, curl piped to bash and sudo use, and shows safer versions. It is useful when you inherit a script, download an installer or want to learn shell scripting.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/shell-script-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the shell script and say how it will be run, if you know. |

---

## 🧪 Example

**📨 Input**

```text
set -e
BACKUP_DIR=$1
cd /var/backups
rm -rf $BACKUP_DIR/*
cp -r /var/app/data $BACKUP_DIR
```

**📬 Output**

```text
Summary
Empties a backup folder you name, then copies the app data into it.

Line by Line
- set -e stops the script at the first error.
- BACKUP_DIR=$1 stores the first argument as the folder name.
- cd /var/backups moves into the backups directory.
- rm -rf $BACKUP_DIR/* deletes everything inside that folder, without asking.
- cp -r copies /var/app/data into the folder.

Risky Parts
If no argument is given, BACKUP_DIR is empty and the delete becomes rm -rf /*, which tries to erase the whole system. Quote and check the variable:
BACKUP_DIR="${1:?Usage: script.sh folder}"
rm -rf -- "${BACKUP_DIR:?}"/*
Also confirm the folder is where you expect before deleting.
```

---

## 💡 Tips

- Paste the whole script, since later lines change earlier ones.
- Say which arguments you will pass.
- Test risky scripts on a copy first.

---

## ⚠️ Limitations

- It cannot run the script or see its real effects.
- Commands from tools it does not know may be explained less precisely.
- It cannot see files or variables the script depends on.

---

## 🔗 Related skills

- 🔐 [Env File Template Generator](../env-file-template-generator/README.md) — Creates a safe .env.example with comments from the variables your code reads
- 🐳 [Dockerfile Reviewer](../dockerfile-reviewer/README.md) — Reviews a Dockerfile for size, caching, security and build-order problems
- 🚨 [Incident Postmortem Writer](../incident-postmortem-writer/README.md) — Turns incident notes into a blameless postmortem with timeline and actions

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
