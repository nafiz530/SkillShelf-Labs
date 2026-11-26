<div align="center">

# 🧹 Meeting Notes Cleaner

**Turns messy meeting notes into decisions, action items with owners, and open questions.**

![Category](https://img.shields.io/badge/Category-Productivity-orange?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/meeting-notes-cleaner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/meeting-notes-cleaner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/productivity/meeting-notes-cleaner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

You took notes during the meeting, and now they are a wall of fragments: "pricing pg TBD", "sam will send draft fri", "logo approved??". The Meeting Notes Cleaner skill turns that wall into the four things everyone actually needs after a meeting: a short neutral **summary** of what was discussed, each **decision** as a one-line statement, **action items** in a table with task, owner, and due date exactly as the notes state them, and **open questions** that someone needs to answer. Names, dates, and numbers survive the trip unchanged; tasks without an owner stay marked `unassigned` instead of being politely assigned to the wrong person. Contradictions and uncertain fragments get flagged in their own section, so "logo approved??" is reported as conditional, not settled.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/meeting-notes-cleaner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** paste your raw notes from the meeting, however messy they are. |

---

## 🧪 Example

**📨 Input**

```text
standup tue:
- pricing page still TBD, need amna's number first
- sam will send the draft by fri
- logo: approved?? or waiting on final check, no one sure
- call the vendor about the domain renewal (who??)
- martins demo went well, everyone liked the charts
```

**📬 Output**

```text
Summary: The team reviewed launch items. The pricing page
stays on hold pending Amna's figures; the draft ships
Friday; the logo decision was not final; and the vendor
needs a call about domain renewal. Martins' demo, especially
its charts, landed well.

Decisions:
- The draft is sent by Friday.

Action items:
| Task | Owner | Due |
| Send the draft | Sam | Friday |
| Provide the pricing figure | Amna | (no date given) |
| Call the vendor about domain renewal | unassigned | (no date given) |

Open questions:
- Is the logo approved, or awaiting a final check?
- What date is "the pricing figure" needed by?

Unclear in the notes:
- "logo approved??" reads as uncertain; treated as open.
```

*(Example output from a real run.)*

---

## 💡 Tips

- Include date, attendees, and the meeting's purpose in the paste; the summary sharpens.
- Fragments are fine; the skill's job is to group, not to judge your typing.
- Check "Unclear in the notes" before you forward the cleaned version.

---

## ⚠️ Limitations

- It reports the notes; it cannot know what was said and not written down.
- Names of people not in the notes are not guessed, only flagged.

---

## 🔗 Related skills

- 📋 [Task Planner](../task-planner/README.md) — turn the action items into a real plan
- 📄 [Document Summarizer](../../writing/document-summarizer/README.md) — for the long written doc, not the fragments
- 🔄 [Weekly Review Workflow](../weekly-review-workflow/README.md) — when those notes become a week

---

<div align="center">

[⬅️ Back to Productivity skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
