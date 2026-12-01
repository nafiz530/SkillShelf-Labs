<div align="center">

# 🧰 SDK Usability Reviewer

**Reviews an SDK's naming, errors and docs from a new user's view.**

![Category](https://img.shields.io/badge/Category-Developer%20Extras-3f3f46?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/sdk-usability-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/sdk-usability-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/sdk-usability-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste SDK examples, errors and docs and get a review from a new user's point of view. It covers naming, error messages and documentation gaps, then ranks fixes by impact and effort. It supports developer experience, API usability and SDK design reviews for library maintainers.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/sdk-usability-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste sample calls, error messages, docs and the first task a newcomer should do. |

---

## 🧪 Example

**📨 Input**

```text
Python SDK. client = Client(k); client.do_req("GET", "/items"). On failure it raises Exception("failed"). The docs have an API list but no quickstart.
```

**📬 Output**

```text
First Impressions: A newcomer can guess the call shape but not what k is, and a failure gives no clue what to do.
Naming:
- Client(k): k hides that it is an API key; use api_key.
- do_req is vague and exposes a raw HTTP style; consider client.items.list().
Errors:
- Exception("failed") gives no status, cause or fix. Use a specific error type with status code, message and a hint.
Docs Gaps: No quickstart, so users do not see install, authenticate and first call in one place.
Top Fixes:
1. Add a 5-line quickstart (high impact, low effort).
2. Raise typed errors with a status and message (high, medium).
3. Rename k to api_key (medium, low).
4. Add resource methods in place of do_req (high, higher effort).
```

---

## 💡 Tips

- Include real error output.
- State who the users are.
- Test the quickstart yourself.

---

## ⚠️ Limitations

- It cannot try the SDK itself.
- Feedback reflects only what you share.
- Real user testing is more reliable.

---

## 🔗 Related skills

- 🚚 [Migration Guide Writer](../migration-guide-writer/README.md) — Writes a step-by-step migration guide between versions or tools
- 🗂️ [Maintainer Triage Planner](../maintainer-triage-planner/README.md) — Plans how an open-source maintainer triages issues and pull requests
- 🧩 [Code Snippet Explainer for Docs](../code-snippet-explainer-for-docs/README.md) — Explains a code snippet in plain words for documentation

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
