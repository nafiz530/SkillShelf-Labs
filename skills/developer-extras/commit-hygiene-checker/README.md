<div align="center">

# 🧼 Commit Hygiene Checker

**Reviews a commit list for size, clarity and mixed changes.**

![Category](https://img.shields.io/badge/Category-Developer%20Extras-3f3f46?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/commit-hygiene-checker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/commit-hygiene-checker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/commit-hygiene-checker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your recent commit messages and get quick feedback on size, clarity and mixed changes. It points out vague messages, suggests how to split big commits and offers cleaner subject lines. It is a simple git commit message checker and commit best practice helper for beginners and teams.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/commit-hygiene-checker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your commit messages, and the changed files if you have them. |

---

## 🧪 Example

**📨 Input**

```text
fix stuff
Add login page and update readme and fix typo in footer
WIP
Update dependencies
```

**📬 Output**

```text
Commit Review:
- fix stuff: vague; says nothing about what changed.
- Add login page and update readme and fix typo in footer: three changes in one commit.
- WIP: unfinished; should not reach the main branch.
- Update dependencies: clear, but name the packages if it is a large update.
Fixes:
- Split the login commit into three commits.
- Squash or finish the WIP commit.
- Check what fix stuff changed; I cannot see the diff.
Better Messages:
- Add login page
- Update README setup steps
- Fix typo in footer text
- Bump dependencies to latest patch versions (if that is accurate)
```

---

## 💡 Tips

- Add the diff summary for better advice.
- Mention your team's message style.
- Fix messages before pushing.

---

## ⚠️ Limitations

- It cannot see your code unless you paste it.
- Rewriting shared history is risky.
- Team styles may differ from its advice.

---

## 🔗 Related skills

- 🗂️ [Maintainer Triage Planner](../maintainer-triage-planner/README.md) — Plans how an open-source maintainer triages issues and pull requests
- 🧩 [Code Snippet Explainer for Docs](../code-snippet-explainer-for-docs/README.md) — Explains a code snippet in plain words for documentation
- 🔀 [Pull Request Description Writer](../pull-request-description-writer/README.md) — Writes a PR description with what, why, testing and risks

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
