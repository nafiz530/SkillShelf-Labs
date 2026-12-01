<div align="center">

# ⏳ Deprecation Notice Writer

**Writes a deprecation notice with timeline and migration path.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/deprecation-notice-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/deprecation-notice-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/deprecation-notice-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Tell it what you are retiring, what replaces it and the key dates, and get a ready-to-publish deprecation notice. It includes a timeline, a migration path and a contact line. It helps API, library and product teams write sunset announcements and end-of-life notices.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/deprecation-notice-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Give the deprecated item, its replacement, the dates and the audience. |

---

## 🧪 Example

**📨 Input**

```text
Deprecate GET /v1/users. Replacement is GET /v2/users. Announce 1 Dec 2026, warnings from 1 Mar 2027, removal 1 Jun 2027. v2 returns the same fields in a data wrapper. Support: the developer forum.
```

**📬 Output**

```text
Notice: GET /v1/users is deprecated as of 1 December 2026. Use GET /v2/users instead, which is the supported version going forward.
Timeline:
- 1 Dec 2026: Deprecation announced. v1 works as normal.
- 1 Mar 2027: v1 responses begin to include deprecation warnings.
- 1 Jun 2027: v1 is removed and requests will fail.
Migration Path:
- Change the request URL from /v1/users to /v2/users.
- v2 returns the same fields inside a data wrapper, so read the list from the data field.
- Test against v2 before 1 March 2027.
Contact: Ask questions on the developer forum.
```

---

## 💡 Tips

- Announce early.
- Show a before and after example.
- Repeat the removal date.

---

## ⚠️ Limitations

- It cannot send or schedule the notice.
- It does not know your users' real usage.
- Dates and policies must come from you.

---

## 🔗 Related skills

- 🚀 [Repo Onboarding Guide Writer](../repo-onboarding-guide-writer/README.md) — Writes a guide that gets a new contributor running in an hour
- 🚚 [Migration Guide Writer](../migration-guide-writer/README.md) — Writes a step-by-step migration guide between versions or tools
- 🗂️ [Maintainer Triage Planner](../maintainer-triage-planner/README.md) — Plans how an open-source maintainer triages issues and pull requests

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
