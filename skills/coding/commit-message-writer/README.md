<div align="center">

# 🧾 Commit Message Writer

**Turns your diff into a clean Conventional Commits message with subject and body.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/commit-message-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/commit-message-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/commit-message-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a git diff, a list of changed files, or a rough "here is what I did" and get back a commit message that follows the Conventional Commits style: a short imperative subject with the right type and scope, a body that explains what changed and why, and footers (`Fixes #123`, `BREAKING CHANGE:`) only when they are real. The skill works from your diff only, so it never invents issue numbers or claims work that is not there. It also tells you when your changes really belong in two or three separate commits, and offers an alternative subject so you can pick the one that reads best in `git log --oneline`.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/commit-message-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** paste your diff (`git diff`), your staged files (`git diff --staged`), or a bullet list of what changed. |

---

## 🧪 Example

**📨 Input**

```diff
+ if (email === "") {
+   setError("Email is required");
+   return;
+ }
+ test("rejects empty email", () => { ... })
```

**📬 Output**

```text
fix(auth): reject empty email at login

Show a validation error instead of sending an empty
email to the API, which returned a 500 and left the
user on a spinner. Adds a regression test.

Alternative subject: fix(login): require email before submit
Why this type: it changes user-facing behavior (bug), so fix.
```

*(Example output from a real run; no issue number was given, so the footer was left out instead of guessed.)*

---

## 💡 Tips

- Include the "why" somewhere (even one line); the body is where future-you lives.
- If your diff mixes a feature with drive-by fixes, say so — the skill will suggest splitting.
- Mention your issue number if you have one; the skill refuses to make one up.

---

## ⚠️ Limitations

- It describes only the changes you paste; it cannot see untracked files or unstaged edits.
- Conventional Commits is a convention, not a tool: your repo still needs commitlint or similar to enforce it.

---

## 🔗 Related skills

- 🔍 [Code Reviewer](../code-reviewer/README.md) — review the change before you write the message
- ⛓️ [Code Review Pipeline](../code-review-pipeline/README.md) — the full review-then-commit flow for bigger diffs
- 🌿 [Git Helper](../git-helper/README.md) — for staging, splitting, and amending the commit itself

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
