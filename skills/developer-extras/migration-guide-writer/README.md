<div align="center">

# 🚚 Migration Guide Writer

**Writes a step-by-step migration guide between versions or tools.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/migration-guide-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/migration-guide-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/migration-guide-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Name the old and new tools or versions and paste sample code, and get a staged migration guide. It maps old calls to new ones, orders steps by risk, adds rollback options and warns about behavior differences. It is a library upgrade, framework migration and version upgrade planning helper.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/migration-guide-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Name the source and target and paste examples of how you use the old one. |

---

## 🧪 Example

**📨 Input**

```text
Migrate a React app from Moment.js to date-fns. Usage: moment().format('YYYY-MM-DD'), moment(a).diff(b, 'days'), moment().add(7, 'days').
```

**📬 Output**

```text
Scope and Assumptions: Three patterns covered, no parsing shown. Assumes date-fns is installed and a test suite exists.
Mapping Table:
| Moment | date-fns |
|---|---|
| moment().format('YYYY-MM-DD') | format(new Date(), 'yyyy-MM-dd') |
| moment(a).diff(b, 'days') | differenceInDays(a, b) |
| moment().add(7, 'days') | addDays(new Date(), 7) |
Steps:
- Add date-fns and keep Moment installed.
- Migrate one file at a time and run tests after each.
- Remove Moment when no imports remain.
Rollback: Use one commit per file so a single commit can be reverted.
Gotchas:
- Tokens are case-sensitive: use yyyy and dd, not YYYY and DD.
- Moment objects are mutable. date-fns returns new dates.
- Pass real Date objects or use parseISO for strings.
```

---

## 💡 Tips

- Share your versions.
- Migrate in small commits.
- Run tests after each stage.

---

## ⚠️ Limitations

- It only covers the usage you paste.
- It cannot run your tests.
- New releases may change the advice.

---

## 🔗 Related skills

- ⏳ [Deprecation Notice Writer](../deprecation-notice-writer/README.md) — Writes a deprecation notice with timeline and migration path
- 🧰 [SDK Usability Reviewer](../sdk-usability-reviewer/README.md) — Reviews an SDK's naming, errors and docs from a new user's view
- 🧼 [Commit Hygiene Checker](../commit-hygiene-checker/README.md) — Reviews a commit list for size, clarity and mixed changes

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
