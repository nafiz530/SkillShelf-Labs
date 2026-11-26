<div align="center">

# 🌿 Git Helper

**Explains what Git is telling you and gives the exact safe commands to fix it.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/git-helper/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/git-helper/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/git-helper/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste the thing Git just printed at you — a merge conflict, a rejected push, a detached HEAD, a scary status — and Git Helper translates it into plain words, then hands you the exact commands to get out of it, one numbered step at a time. Destructive commands come with a warning and a backup step first, so a bad morning never becomes a lost afternoon. Every answer ends with what a working `git status` should look like afterwards, and an undo path when one exists. It is the difference between copy-pasting a Stack Overflow answer and understanding the three lines you are about to run.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/git-helper/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** paste the Git output that confused you, plus one line on what you were trying to do. |

---

## 🧪 Example

**📨 Input**

```text
CONFLICT (content): Merge conflict in app.py
Automatic merge failed; fix conflicts and then commit the result.
(What I was doing: merging main into my branch. I panicked.)
```

**📬 Output**

```text
What Git is saying: Git tried to merge main into your branch, but
both sides changed the same lines in app.py, so it stopped and is
waiting for you to pick what the file should say.

What to do:
1. Open app.py and find the blocks between these markers:
   <<<<<<< HEAD, =======, >>>>>>> main
   Keep the lines you want, delete the markers and the lines you do not.
2. git add app.py
3. git commit   (Git already wrote the merge message for you)

Safety: nothing was deleted; both versions are in the file right now.
If it still fails: paste `git status` and the first 10 lines of app.py.

After a clean merge, git status shows "nothing to commit, working tree clean"
on your branch, and the merge is in `git log --oneline -1` as a merge commit.
```

*(Example output from a real run; the panic was handled kindly.)*

---

## 💡 Tips

- Always paste the full Git output, not a paraphrase; the words in the message carry the diagnosis.
- Run `git status` and paste it when asked — it is the single most useful command in this skill.
- If you are mid-rebase, say so; rebase and merge conflicts resolve differently.

---

## ⚠️ Limitations

- It cannot run Git for you; you run every command yourself, which is the point.
- For anything that rewrites pushed history, read the safety note twice before continuing.

---

## 🔗 Related skills

- 🐞 [Explain an Error](../explain-error/README.md) — for non-Git errors and stack traces
- 🧾 [Commit Message Writer](../commit-message-writer/README.md) — once the conflict is resolved, write the commit
- 🪤 [Gotchas: Git and GitHub](../../../gotchas/README.md) — the repo's quick table of common Git mistakes and fixes

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
