<div align="center">

# 🐳 Container Security Hardening Checker

**Reviews a container setup for common hardening gaps.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/container-security-hardening-checker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/container-security-hardening-checker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/container-security-hardening-checker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a Dockerfile, docker-compose file or Kubernetes pod spec and get a container security hardening review. It flags running as root, unpinned base images, secrets in environment variables, excess packages and risky runtime options, and rates each by severity. You get a corrected file and a list of runtime settings to add. Informational only, not a certified audit.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/container-security-hardening-checker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the Dockerfile or container config and say where it will run. |

---

## 🧪 Example

**📨 Input**

```text
FROM node:latest
COPY . /app
WORKDIR /app
RUN npm install
ENV DB_PASSWORD=hunter2
CMD ["node", "server.js"]
```

**📬 Output**

```text
Summary: High risk - a secret in the image, root user and an unpinned base.
Findings:
| Gap | Severity | Fix |
|---|---|---|
| Password in ENV is stored in image layers | High | Pass it at runtime from a secret store; rotate this one |
| Runs as root | High | Add USER node |
| node:latest changes without notice | Medium | Pin a version tag or digest |
Hardened Dockerfile:
FROM node:20.11-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev
COPY . .
USER node
CMD ["node", "server.js"]
Still Needed: read-only root filesystem, drop all capabilities, resource limits, and image scanning in CI.
```

---

## 💡 Tips

- Redact real secrets before pasting.
- Include the compose or pod spec, not only the Dockerfile.
- Scan the built image with a scanner too.

---

## ⚠️ Limitations

- It cannot scan image contents or dependencies for known vulnerabilities.
- It cannot see your runtime or network setup.
- Fixes may need testing for your application.

---

## 🔗 Related skills

- 💻 [Terminal Shortcut Coach](../terminal-shortcut-coach/README.md) — Teaches time-saving terminal shortcuts for your shell and tasks
- ⏪ [Release Rollback Planner](../release-rollback-planner/README.md) — Plans a safe rollback with triggers, steps and checks
- 🌊 [Infrastructure Drift Analyzer](../infrastructure-drift-analyzer/README.md) — Explains why live infrastructure differs from code and how to reconcile it

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
