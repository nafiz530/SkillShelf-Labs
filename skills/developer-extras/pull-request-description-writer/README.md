<div align="center">

# 🔀 Pull Request Description Writer

**Writes a PR description with what, why, testing and risks.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/pull-request-description-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/pull-request-description-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/pull-request-description-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your diff or a summary of the change and the reason for it, and get a clear pull request description. It covers what changed, why, testing, risks and reviewer notes. It helps developers write better PR descriptions, speed up code review and avoid missing context.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/pull-request-description-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the diff or change summary, the reason and any test results. |

---

## 🧪 Example

**📨 Input**

```text
Added retry with exponential backoff to the payment webhook sender. Max 3 retries, set by RETRY_MAX env var. Added unit tests. No schema changes. Reason: customers miss webhooks when our endpoint blips.
```

**📬 Output**

```text
What: Adds retry with exponential backoff to the payment webhook sender. It retries up to 3 times, configurable with the RETRY_MAX environment variable.
Why: Customers miss webhooks when the receiving endpoint briefly fails.
Testing:
- Unit tests were added for the retry logic.
- Manual or load testing was not stated; please fill in if done.
Risks:
- Receivers may get the same webhook more than once, so they must handle duplicates.
- Retries add load during outages.
- No schema changes, so rollback means reverting the PR or setting RETRY_MAX to 0 if supported.
Reviewer Notes: Start with the retry loop and the config read. Check how the delay grows between attempts.
```

---

## 💡 Tips

- Include test results you actually ran.
- Mention breaking changes first.
- Keep PRs small.

---

## ⚠️ Limitations

- It cannot read your repository, only what you paste.
- It cannot verify that tests pass.
- Risk analysis depends on the details you share.

---

## 🔗 Related skills

- 📝 [Issue Template Writer](../issue-template-writer/README.md) — Writes issue templates for bugs, features and questions
- 📐 [Tech Spec Outliner](../tech-spec-outliner/README.md) — Outlines a technical spec with goals, design, risks and open questions
- ⏳ [Deprecation Notice Writer](../deprecation-notice-writer/README.md) — Writes a deprecation notice with timeline and migration path

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
