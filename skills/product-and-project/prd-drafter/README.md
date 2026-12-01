<div align="center">

# 📋 PRD Drafter

**Drafts a product requirements doc with goals, scope and open questions.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/prd-drafter/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/prd-drafter/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/prd-drafter/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give a product idea and get a first-draft PRD (product requirements document) with the problem, goals, success metrics, scope, requirements and open questions. It clearly marks assumptions and proposals so your team can review and challenge them. Handy for product managers, founders and engineers writing feature specs, product briefs and requirement docs.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/prd-drafter/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the product idea, who it is for and the problem it solves, plus any known numbers. |

---

## 🧪 Example

**📨 Input**

```text
Job board for nurses. Users repeat the same search (city + shift type) every day. Add saved searches with an email alert for new jobs. Mobile web users are about 70% of traffic.
```

**📬 Output**

```text
Problem: Nurses re-enter the same city and shift filters daily to find new jobs. This wastes time and they miss jobs posted between visits.
Goals:
- Cut repeat searches per active user (metric proposed: searches per user per week, baseline needed).
- Increase return visits within 48 hours of a new matching job (metric proposed: return rate from alert emails).
Scope:
- In: save a search, name it, edit or delete it, daily email alert, mobile web layout.
- Out: push notifications, mobile app, saved-search sharing.
Requirements:
- Must: save current filters in one tap; send at most one email per day per user; unsubscribe link per alert.
- Nice: instant alerts for premium users.
Open Questions: What limit on saved searches per user (owner: product)? Is email consent already covered by our terms (owner: legal)?
```

---

## 💡 Tips

- Include any real numbers you have, such as traffic share.
- State deadlines and constraints up front.
- Use the Open Questions list as your meeting agenda.

---

## ⚠️ Limitations

- It does not have your analytics or user research.
- Proposed metrics need real baselines from your team.
- Technical feasibility and effort are out of scope.

---

## 🔗 Related skills

- 📣 [Status Update Writer](../status-update-writer/README.md) — Writes a short project status update: progress, risks and next steps
- 🔄 [Sprint Retro Facilitator](../sprint-retro-facilitator/README.md) — Runs a structured retro and turns feedback into clear actions
- 🧮 [RICE Roadmap Prioritizer](../rice-roadmap-prioritizer/README.md) — Scores and ranks features using RICE with stated assumptions

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
