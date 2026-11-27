<div align="center">

# ⚙️ Changelog Generator

**Turns a list of commits or merged PRs into a Keep-a-Changelog entry.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/changelog-generator/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/changelog-generator/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/changelog-generator/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your commit list and out comes the release's changelog entry: every commit translated to user impact, sorted into Keep-a-Changelog groups, internal noise (refactors, CI, dependency bumps) dropped but listed for audit, duplicates merged, and a suggested version bump with reasoning. Releases stop shipping with various fixes and improvements.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/changelog-generator/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the commit list (git log or PR titles) and the version. |

---

## 🧪 Example

**📨 Input**

```text
Releasing v0.3.0. Commits: feat: dark mode toggle; fix: login redirect loop; chore: bump deps; refactor: extract theme utils; fix: login redirect loop (again); feat: /health endpoint; style: button spacing.
```

**📬 Output**

> ## [0.3.0] — 2026-11-27
> ### Added
> - Dark mode toggle in settings
> - /health endpoint for uptime checks
> ### Fixed
> - Login redirect loop
> 
> Dropped: bump deps (invisible), extract theme utils (refactor), button spacing (cosmetic — judgment call; say if users complained).
> Suggested bump: 0.3.0 confirmed — two features, one fix, so minor.

---

## 💡 Tips

- Squash-merge PRs make the best raw material — one PR, one line.
- Keep the dropped list; the audit trail pays for itself.

---

## ⚠️ Limitations

- It reads given commits; it cannot inspect your git history.
- User-facing narrative release notes are the Release Notes Writer's job.

---

## 🔗 Related skills

- 🚀 [Release Notes Writer](../release-notes-writer/README.md) — the narrative layer on this entry
- 🧾 [Commit Message Writer](../../coding/commit-message-writer/README.md) — write today's commits for tomorrow's changelog

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
