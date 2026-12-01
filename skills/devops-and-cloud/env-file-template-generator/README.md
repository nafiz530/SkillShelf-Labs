<div align="center">

# 🔐 Env File Template Generator

**Creates a safe .env.example with comments from the variables your code reads.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/env-file-template-generator/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/env-file-template-generator/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/env-file-template-generator/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give it the code or config of your project and get a clean .env.example file listing every environment variable, with comments and safe placeholder values. It marks which variables are required, which have defaults and which are secrets. It is useful for onboarding developers, open-sourcing a project and keeping API keys and passwords out of version control.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/env-file-template-generator/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code lines that read environment variables, never your real .env file. |

---

## 🧪 Example

**📨 Input**

```text
os.environ["DATABASE_URL"]
os.getenv("PORT", "8000")
os.environ["PAYMENT_API_KEY"]
os.getenv("DEBUG", "false")
```

**📬 Output**

```text
Template
# Database connection string (required)
DATABASE_URL=postgres://user:password@localhost:5432/appdb

# Port the server listens on (optional, default 8000)
PORT=8000

# Secret key for the payment provider (required, never commit a real one)
PAYMENT_API_KEY=replace-me

# Turn on debug logging (optional, default false)
DEBUG=false

Required vs Optional
Required, because the code uses os.environ[...] and fails if missing: DATABASE_URL, PAYMENT_API_KEY. Optional, because they have defaults: PORT, DEBUG.

Safety Check
Copy this file to .env and fill in real values. Add .env to .gitignore. Keep only .env.example in git.
```

---

## 💡 Tips

- Paste variable names only, never real values.
- Say which services need credentials.
- Add the template to your README setup section.

---

## ⚠️ Limitations

- It can only list variables it sees in what you paste.
- Placeholder formats may need adjusting to your services.
- It cannot check whether your real secrets were already leaked.

---

## 🔗 Related skills

- ⏰ [Cron Expression Explainer](../cron-expression-explainer/README.md) — Explains a cron schedule in plain English and builds one from a description
- 🐚 [Shell Script Explainer](../shell-script-explainer/README.md) — Walks through a shell script line by line and flags risky commands
- ⚙️ [GitHub Actions Workflow Writer](../github-actions-workflow-writer/README.md) — Drafts a CI workflow for tests, linting and deploys from a project description

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
