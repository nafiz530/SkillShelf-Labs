<div align="center">

# 🛠️ Technical Blog Editor

**Edits a technical post for clarity, order and beginner-friendliness.**

![Category](https://img.shields.io/badge/Category-Writing-green?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/technical-blog-editor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/technical-blog-editor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/writing/technical-blog-editor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a technical blog post draft and get an editor's review. The skill checks structure, missing steps, jargon and tone for beginners, tightens the wording and writes a clearer introduction. It works for programming tutorials, how-to guides, developer documentation and engineering blog posts.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/technical-blog-editor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your draft and say who the reader is and what they should achieve. |

---

## 🧪 Example

**📨 Input**

```text
Draft: Virtual environments isolate stuff. Just run venv and activate it, then pip install and you're done. Obviously you need your requirements file first.
```

**📬 Output**

```text
Overall Verdict: The idea is right, but the draft is too terse. It gives no commands, so a beginner cannot follow it.
Structure Fixes:
- Add prerequisites first (Python installed, a project folder, requirements.txt).
- Add steps in order: create, activate, install, check.
Clarity Edits:
- Replace 'isolate stuff' with 'keeps each project's packages separate'.
- Remove 'just' and 'obviously'.
- Give the exact commands: python -m venv .venv, then source .venv/bin/activate (Windows: .venv\Scripts\activate), then pip install -r requirements.txt.
Beginner Gaps: Explain what 'activate' changes and how to leave with 'deactivate'.
Revised Intro: A virtual environment keeps each Python project's packages separate, so installing one project's tools cannot break another. In this post you will create one, install a project's requirements and confirm it works. You need Python 3 and a requirements.txt file.
```

---

## 💡 Tips

- Include the versions of the tools you use.
- Say whether the reader is a beginner or experienced.
- Test your commands on a clean machine.

---

## ⚠️ Limitations

- It cannot run your code or confirm the commands work.
- It may miss errors in fast-changing tools.
- It edits one draft at a time and does not manage a series.

---

## 🔗 Related skills

- 📄 [Executive Summary Writer](../executive-summary-writer/README.md) — Compresses a long report into a one-page summary for busy readers
- 📚 [Book Proposal Writer](../book-proposal-writer/README.md) — Builds a book proposal with pitch, audience, outline and sample plan
- 🧾 [Whitepaper Writer](../whitepaper-writer/README.md) — Builds an evidence-led whitepaper with a clear thesis and sections

---

<div align="center">

[⬅️ Back to Writing skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
