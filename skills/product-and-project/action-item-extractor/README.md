<div align="center">

# ✅ Action Item Extractor

**Pulls owners, tasks and due dates out of notes or chats.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/action-item-extractor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/action-item-extractor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/action-item-extractor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste meeting notes, a chat thread or an email chain and get a tidy list of action items with owners and due dates. It separates real tasks from discussion, records decisions, and flags anything with no owner so nothing slips through. Useful for meeting minutes, follow-up emails, to-do lists and project tracking.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/action-item-extractor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the meeting notes, chat or email thread, and add the meeting date if you have it. |

---

## 🧪 Example

**📨 Input**

```text
Launch sync, Mon 2 Mar. Present: Priya, Sam, Lee.
Priya will send the final pricing page copy to Sam by Wednesday.
Sam said he'd fix the signup bug before Friday.
We agreed to launch on 20 March, not 13 March.
Someone needs to tell the support team about the new plan names.
Lee to book the demo room for the team walkthrough, no date yet.
```

**📬 Output**

```text
Action Items:
| Task | Owner | Due |
|---|---|---|
| Send final pricing page copy to Sam | Priya | Wed 4 Mar |
| Fix the signup bug | Sam | Fri 6 Mar |
| Book demo room for team walkthrough | Lee | No date |
| Tell support team about new plan names | Unassigned | No date |
Decisions:
- Launch moves to 20 March instead of 13 March.
Needs Owner:
- Tell support team about new plan names (no owner or date stated).
- Lee's room booking has no date; ask Lee to confirm.
```

---

## 💡 Tips

- Include the meeting date so Friday becomes a real date.
- Paste attendee names to avoid mix-ups on first names.
- Send the Needs Owner list back to the group.

---

## ⚠️ Limitations

- It cannot tell who was meant if notes never say.
- It only sees what you paste, not what was said aloud.
- It does not send reminders or update trackers.

---

## 🔗 Related skills

- 📝 [User Story Writer](../user-story-writer/README.md) — Writes user stories with acceptance criteria from a plain request
- 📣 [Status Update Writer](../status-update-writer/README.md) — Writes a short project status update: progress, risks and next steps
- 🔄 [Sprint Retro Facilitator](../sprint-retro-facilitator/README.md) — Runs a structured retro and turns feedback into clear actions

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
