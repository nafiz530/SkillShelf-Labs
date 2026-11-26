<div align="center">

# ⛓️ Code Review Pipeline

**Runs a staged review on bigger diffs: triage, file-by-file comments, and a merge verdict.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-review-pipeline/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-review-pipeline/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/code-review-pipeline/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

This is the Code Reviewer skill's bigger sibling, built for the diff that has several files and real stakes. It runs as a pipeline with stages and gates: **Stage 1 triages** every finding by severity (🔴 bug or risk, 🟡 smells like a bug, 🔵 style) and writes a one-paragraph summary of what the change does — if anything looks exploitable, it goes in the first line. **Stage 2 walks the diff file by file**, giving each finding a location, a problem, a why, a fix, and a merge label (blocker, non-blocking, nit). **Stage 3 delivers the verdict** — merge as-is, merge after blockers, or needs rework — plus a merge checklist and up to three follow-ups. The structure is the point: a maintainer can read the top and act, or read it all and understand why.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-review-pipeline/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** paste the diff or files, plus one line each on what the project does and how risky it is. |

---

## 🧪 Example

**📨 Input**

```text
A two-file diff: settings.py adds a function that reads a JSON
config from a user-supplied path; helpers.py adds its tests.
Project: internal tool, but it runs on the deployment box.
```

**📬 Output**

```text
Summary: adds load_config(path) which reads JSON from a caller-
given path, plus three tests.

Triage: 1 🔴 (path not validated), 2 🟡 (silent except,
unclear fallback), 3 🔵 (naming, spacing, import order)

settings.py
  🔴 blocker — path used directly: a caller can pass
  "../../etc/passwd". Fix: resolve and check the path stays
  inside the config dir before opening.
  🟡 non-blocking — except: passes; user gets no error hint.
  Fix: log and re-raise with the filename.

helpers.py
  🟡 non-blocking — fallback value is undefined if key
  missing; document it or assert. 🔵 nit — import order.

Verdict: Merge after blockers fixed (1 blocker: path validation)
Merge checklist: run pytest; update the config docs table.
Follow-ups: 1) move path check into helpers, 2) add a
missing-file test, 3) pin the JSON schema version.
```

*(Example output from a real run, shortened to fit this page.)*

---

## 💡 Tips

- Give it stakes ("prototype" or "production"): the verdict bar moves accordingly.
- Paste the full diff, not a summary; the pipeline's value is completeness.
- For a single function review, use the lighter Code Reviewer skill instead.

---

## ⚠️ Limitations

- It reviews the paste only; repo-wide concerns (config, CI, dependencies) are follow-ups at best.
- The verdict is a strong opinion backed by the findings you pasted, not a guarantee.

---

## 🔗 Related skills

- 🔍 [Code Reviewer](../code-reviewer/README.md) — the one-function, fast-feedback version
- 🧪 [Test Writer](../test-writer/README.md) — turn the blockers found into regression tests
- 🧾 [Commit Message Writer](../commit-message-writer/README.md) — once the verdict is green
- ⛓️ [Review Before Merge workflow](../../../workflows/review-before-merge.md) — this skill in a documented end-to-end flow

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
