<div align="center">

# 🔍 Developer Docs Audit Planner

**Plans an audit of developer docs with tasks and success measures.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/developer-docs-audit-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/developer-docs-audit-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/developer-docs-audit-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Plans an audit of developer documentation, such as API references, SDK guides and quickstarts. It defines the scope, picks checks for accuracy, code samples and findability, assigns tasks with effort, and sets measurable success goals. It gives technical writers and documentation managers a realistic timeline and a fix backlog structure.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/developer-docs-audit-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your docs set, size, audience, team and the main pain points. |

---

## 🧪 Example

**📨 Input**

```text
Docs for a payments API and two SDKs, about 120 pages, 2 writers and 1 engineer part-time. Problems: code samples break, many support tickets about authentication, new users say setup takes too long. We have search logs and ticket data.
```

**📬 Output**

```text
Audit Scope: 120 pages across the API reference, quickstart, auth guide and SDK guides. Audience: new integrators. Questions: Are samples correct? Can a new user make a first call quickly? Why do auth tickets happen?
Tasks: 1) Run every code sample in a clean environment (engineer, 3 days). 2) Review the quickstart and auth guide by a new-user walkthrough (writer 1, 3 days). 3) Tag top 20 ticket topics to pages (writer 2, 2 days). 4) Check the 30 most visited pages for accuracy (both writers, 5 days). 5) Write the findings and a fix backlog ranked by impact.
Success Measures: Samples passing: baseline to be measured, target 100%. Time to first successful call: baseline measured in the walkthrough, target under 15 minutes. Auth-related tickets: target 30% lower within 90 days after fixes.
Timeline: Week 1 scope and data. Week 2 sample and quickstart tests. Week 3 accuracy review and ticket mapping. Week 4 findings, backlog and fixes planned.
Assumptions: Test sandbox keys are available, the engineer is free for 3 days, and ticket data can be tagged by page.
```

---

## 💡 Tips

- Share ticket or search data to focus the audit.
- Test every code sample in a clean setup.
- Limit the first audit to the top pages by traffic.

---

## ⚠️ Limitations

- It cannot read your docs site.
- Effort estimates are rough and depend on your team.
- It plans the audit but does not run it.

---

## 🔗 Related skills

- 🧬 [API Versioning Strategy Advisor](../api-versioning-strategy-advisor/README.md) — Compares API versioning approaches and recommends one
- ⚙️ [Config File Explainer](../config-file-explainer/README.md) — Explains each setting in a config file and its risks
- ✅ [Code Review Checklist Builder](../code-review-checklist-builder/README.md) — Builds a code review checklist for your stack and team

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
