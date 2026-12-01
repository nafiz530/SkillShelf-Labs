<div align="center">

# 🌿 Git Branch Strategy Explainer

**Explains branching models and picks a simple one for your team size.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/git-branch-strategy-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/git-branch-strategy-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/git-branch-strategy-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Tell it your team size and how you release, and get a plain-language comparison of Git branching strategies with one clear recommendation. It explains trunk-based development, GitHub flow and Git flow and shows the exact branch names and daily steps. A good fit for small teams, new developers and anyone setting up pull request rules.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/git-branch-strategy-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your team size, how often you release and which Git host you use. |

---

## 🧪 Example

**📨 Input**

```text
We are 3 developers on a web app. We deploy to one live site about once a week. We use GitHub. Some of us are new to Git.
```

**📬 Output**

```text
Your Situation: 3 developers, one live version, weekly deploys, GitHub, mixed Git skill.
Options:
- Trunk-based: everyone commits to main in tiny steps. Needs strong tests.
- GitHub flow: short feature branches, pull request, merge to main. Simple.
- Git flow: long-lived develop and release branches. Heavy for one live version.
Recommendation: GitHub flow. It matches one live version and gives newer people the safety of reviews.
Daily Workflow: 1) git switch -c feature/login-fix from main. 2) Commit small changes. 3) Open a pull request. 4) A teammate reviews. 5) Merge to main and deploy. 6) Delete the branch.
Rules: keep branches under 3 days, protect main so it needs a review, and never commit directly to main.
```

---

## 💡 Tips

- Say if you must support old versions.
- Mention if you have automated tests.
- Start simple and add rules only when needed.

---

## ⚠️ Limitations

- It cannot see your repository or its history.
- It does not configure your Git host.
- Large organizations may need more process than it suggests.

---

## 🔗 Related skills

- 🛟 [Disaster Recovery Plan Writer](../disaster-recovery-plan-writer/README.md) — Writes a recovery plan with RTO, RPO, roles and failover steps
- 🐧 [Linux Command Finder](../linux-command-finder/README.md) — Turns a plain-English task into the right Linux command with a safe example
- 🐳 [Docker Compose Builder](../docker-compose-builder/README.md) — Builds a docker-compose file for a described multi-service app

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
