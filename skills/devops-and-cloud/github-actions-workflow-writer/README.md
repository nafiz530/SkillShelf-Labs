<div align="center">

# ⚙️ GitHub Actions Workflow Writer

**Drafts a CI workflow for tests, linting and deploys from a project description.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/github-actions-workflow-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/github-actions-workflow-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/github-actions-workflow-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your project and get a ready-to-commit GitHub Actions workflow file for continuous integration. It covers running tests, linting, dependency caching and optional deploys, for languages like Node, Python and Go. You also get a plain explanation and a list of secrets or settings to configure. It suits new repositories and teams adding CI/CD for the first time.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/github-actions-workflow-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your language, test and lint commands, and when the workflow should run. |

---

## 🧪 Example

**📨 Input**

```text
Node project. Run npm run lint and npm test on every push and pull request. Node 22. No deploy yet.
```

**📬 Output**

```text
Workflow File (.github/workflows/ci.yml)
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: {node-version: 22, cache: npm}
      - run: npm ci
      - run: npm run lint
      - run: npm test

What It Does
On every push and pull request it checks out the code, installs Node 22 with npm caching, installs dependencies exactly from the lockfile, then lints and tests. Any failing step fails the run.

Setup Needed
Nothing yet. Commit the file and push. Add a deploy job later, with secrets stored in the repository settings.
```

---

## 💡 Tips

- Give exact commands you run locally.
- Say which branches should trigger deploys.
- Test the workflow on a branch before merging.

---

## ⚠️ Limitations

- It cannot run the workflow to check it works.
- Action versions change, so check current ones.
- Complex pipelines like matrix builds need more detail from you.

---

## 🔗 Related skills

- 🐳 [Dockerfile Reviewer](../dockerfile-reviewer/README.md) — Reviews a Dockerfile for size, caching, security and build-order problems
- 🚨 [Incident Postmortem Writer](../incident-postmortem-writer/README.md) — Turns incident notes into a blameless postmortem with timeline and actions
- 🛡️ [Terraform Plan Reviewer](../terraform-plan-reviewer/README.md) — Reads a Terraform plan and highlights destructive or risky changes

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
