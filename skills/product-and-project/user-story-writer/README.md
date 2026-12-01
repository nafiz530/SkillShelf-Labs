<div align="center">

# 📝 User Story Writer

**Writes user stories with acceptance criteria from a plain request.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/user-story-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/user-story-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/user-story-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a feature in plain words and get a ready-to-use user story with acceptance criteria. It follows the classic As a, I want, so that format and adds Given, When, Then checks that testers and developers can both use. Good for backlog grooming, sprint planning, Jira or Trello tickets, and agile beginners.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/user-story-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the feature or need in a sentence or two, and say who the users are. |

---

## 🧪 Example

**📨 Input**

```text
Users keep forgetting their password and emailing us. We need a way for them to reset it themselves.
```

**📬 Output**

```text
Story: As a registered user, I want to reset my password by email so that I can get back into my account without contacting support.
Acceptance Criteria:
- Given I am on the login page, when I choose Forgot password, then I can enter my email address.
- Given the email belongs to an account, when I submit it, then a reset link is sent within one minute.
- Given I open a valid link, when I enter a new password that meets the rules, then it is saved and I am signed in.
- Given the reset is complete, then the link cannot be used again.
Edge Cases:
- Email not found: show the same confirmation message so accounts are not revealed.
- Link expired or already used: show a clear message and offer to send a new link.
Open Questions: How long should a link stay valid (for example 30 minutes)? Should other sessions be signed out after a reset?
```

---

## 💡 Tips

- Name the user type, such as admin or new customer.
- Describe the problem, not the solution.
- Ask for a split if the first story feels too big.

---

## ⚠️ Limitations

- It does not know your product, so criteria may need tuning.
- It cannot size or estimate effort.
- Technical constraints must come from your team.

---

## 🔗 Related skills

- 🚦 [Release Readiness Reviewer](../release-readiness-reviewer/README.md) — Checks a release against a readiness list and gives a go or no-go
- ✅ [Action Item Extractor](../action-item-extractor/README.md) — Pulls owners, tasks and due dates out of notes or chats
- 📋 [PRD Drafter](../prd-drafter/README.md) — Drafts a product requirements doc with goals, scope and open questions

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
