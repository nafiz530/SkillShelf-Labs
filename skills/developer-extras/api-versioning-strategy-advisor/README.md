<div align="center">

# 🧬 API Versioning Strategy Advisor

**Compares API versioning approaches and recommends one.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/api-versioning-strategy-advisor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/api-versioning-strategy-advisor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/api-versioning-strategy-advisor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Compares API versioning strategies, including URL path, header, query parameter and date-based versions, and recommends one for your situation. It weighs clarity, caching, client effort, tooling and your own maintenance cost, then lists trade-offs and assumptions. You also get a deprecation and migration plan for managing breaking changes in REST or HTTP APIs.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/api-versioning-strategy-advisor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your API, its consumers, how often breaking changes happen and how fast clients update. |

---

## 🧪 Example

**📨 Input**

```text
Public REST API, 300 external integrators, many mobile apps that update slowly (months). We expect about one breaking change per year. Docs generated from OpenAPI. We sit behind an API gateway.
```

**📬 Output**

```text
Options Compared:
| Approach | Clarity | Caching | Client effort | Our effort |
| URL path (/v2/) | High | Easy | Low | Medium, two versions live |
| Header (Accept-Version) | Low, hidden | Harder | Medium | Medium |
| Query (?v=2) | Medium | Risky | Low | Low |
| Date-based | Medium | Fine | Medium | High, many versions |
Recommendation: URL path major versions (/v1, /v2), with only additive changes inside a version. It is the most visible to integrators and works with gateways, caches and OpenAPI docs.
Trade-offs: You run two versions at once during migration, and URLs change on a major bump. Header versioning would keep URLs clean but is harder for integrators to see and debug.
Assumptions: Breaking changes stay rare, slow mobile clients need long overlap, and the gateway can route by path.
Migration Plan: Announce the new version 12 months ahead, add Deprecation and Sunset headers to the old one, publish a migration guide, email integrators at 12, 6, 3 and 1 months, then retire the old version.
```

---

## 💡 Tips

- Say how slow your slowest client is to update.
- Share your gateway and docs tools.
- Define what counts as breaking in your team.

---

## ⚠️ Limitations

- It cannot see real usage data from your API.
- Advice is a recommendation, not a fixed rule.
- It does not implement the versioning for you.

---

## 🔗 Related skills

- 🗂️ [Changelog Entry Sorter](../changelog-entry-sorter/README.md) — Sorts raw changes into clean changelog sections
- 🔍 [Developer Docs Audit Planner](../developer-docs-audit-planner/README.md) — Plans an audit of developer docs with tasks and success measures
- 📚 [Error Code Catalog Writer](../error-code-catalog-writer/README.md) — Writes a catalog of error codes with causes and fixes

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
