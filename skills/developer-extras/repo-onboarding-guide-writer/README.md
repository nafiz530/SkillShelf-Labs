<div align="center">

# 🚀 Repo Onboarding Guide Writer

**Writes a guide that gets a new contributor running in an hour.**

![Category](https://img.shields.io/badge/Category-Developer%20Extras-3f3f46?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/repo-onboarding-guide-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/repo-onboarding-guide-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/repo-onboarding-guide-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give it the facts about your repository and get a clear getting-started guide for new contributors. It lists prerequisites, exact setup commands, a check that everything works and a first task. It is a CONTRIBUTING and README onboarding helper for open-source and team projects.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/repo-onboarding-guide-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the tools, setup and test commands and any known problems. |

---

## 🧪 Example

**📨 Input**

```text
Node 20, npm, Postgres via docker compose (service db). Copy .env.example to .env. npm run dev serves on port 3000. npm test runs tests. CONTRIBUTING.md explains the PR process.
```

**📬 Output**

```text
Prerequisites: Node 20, npm, Docker with Compose, Git.
Setup Steps:
- git clone <repo-url> and cd into the folder
- cp .env.example .env
- docker compose up -d db
- npm install
- npm run dev
Verify It Works: Open http://localhost:3000 and run npm test. Tests should pass.
First Contribution: Pick a small docs fix or a label-marked starter issue, then follow CONTRIBUTING.md for the PR process.
Common Problems:
- Port 3000 busy: stop the other process or change the port in .env if supported.
- Database connection error: confirm the db container is running with docker compose ps.
```

---

## 💡 Tips

- Test the guide on a fresh machine.
- Add known pitfalls.
- Link to the code of conduct.

---

## ⚠️ Limitations

- It cannot run your setup to confirm it works.
- Operating system differences need your input.
- The guide is only as accurate as your facts.

---

## 🔗 Related skills

- 📐 [Tech Spec Outliner](../tech-spec-outliner/README.md) — Outlines a technical spec with goals, design, risks and open questions
- ⏳ [Deprecation Notice Writer](../deprecation-notice-writer/README.md) — Writes a deprecation notice with timeline and migration path
- 🧰 [SDK Usability Reviewer](../sdk-usability-reviewer/README.md) — Reviews an SDK's naming, errors and docs from a new user's view

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
