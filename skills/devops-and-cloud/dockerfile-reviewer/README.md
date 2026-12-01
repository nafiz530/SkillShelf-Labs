<div align="center">

# 🐳 Dockerfile Reviewer

**Reviews a Dockerfile for size, caching, security and build-order problems.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/dockerfile-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/dockerfile-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/dockerfile-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a Dockerfile and get a review of image size, layer caching, build order and container security. It catches common problems like using the latest tag, running as root, copying files in the wrong order and leaving secrets in layers. You get a ranked list of fixes and an improved Dockerfile you can try right away.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/dockerfile-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your Dockerfile and mention the language and any build or size problems. |

---

## 🧪 Example

**📨 Input**

```text
FROM node:latest
COPY . /app
WORKDIR /app
RUN npm install
EXPOSE 3000
CMD ["node", "server.js"]
```

**📬 Output**

```text
Summary
Builds a Node app. Works, but builds are slow, the image is large and it runs as root.

Findings
| Severity | Problem | Fix |
| High | Runs as root | Add USER node |
| Medium | node:latest is unpinned and large | Pin a version, use a slim tag |
| Medium | COPY . before install breaks caching | Copy package files first |
| Low | npm install is not reproducible | Use npm ci --omit=dev |

Improved Dockerfile
FROM node:22-slim
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev
COPY . .
USER node
EXPOSE 3000
CMD ["node", "server.js"]

Also Do
Add a .dockerignore with node_modules, .git and .env so secrets and junk stay out of the image.
```

---

## 💡 Tips

- Include your .dockerignore if you have one.
- Mention the current image size and build time.
- Build before and after to compare.

---

## ⚠️ Limitations

- It cannot build the image to verify the result.
- Advice depends on the app type, which it may only guess.
- It does not scan the image for known vulnerabilities.

---

## 🔗 Related skills

- 🐚 [Shell Script Explainer](../shell-script-explainer/README.md) — Walks through a shell script line by line and flags risky commands
- ⚙️ [GitHub Actions Workflow Writer](../github-actions-workflow-writer/README.md) — Drafts a CI workflow for tests, linting and deploys from a project description
- 📋 [Runbook Builder](../runbook-builder/README.md) — Writes a step-by-step operations runbook with checks and rollback steps

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
