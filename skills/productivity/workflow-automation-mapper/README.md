<div align="center">

# ⚙️ Workflow Automation Mapper

**Finds repetitive steps and maps which tools could automate them.**

![Category](https://img.shields.io/badge/Category-Productivity-orange?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/workflow-automation-mapper/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/workflow-automation-mapper/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/productivity/workflow-automation-mapper/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a repeating work process and get it broken into steps, scored for automation and mapped to tool types that could handle it. You see the estimated hours saved, the risks and one small first step to try. Great for no-code automation, workflow optimization, admin work, invoicing, reporting and anyone drowning in copy-paste tasks.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/workflow-automation-mapper/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the process, how often it runs, how long it takes and the tools you use. |

---

## 🧪 Example

**📨 Input**

```text
Every Friday I get orders from an email inbox, copy them into a spreadsheet, create invoices in an invoicing tool, then email each to the client and chase late payers. It takes me about 3 hours a week.
```

**📬 Output**

```text
Assumptions: 4 Fridays a month, about 3 hours per run (12 hours a month), spreadsheet and invoicing tool both available.
Step Map:
| Step | Type | Fit |
|---|---|---|
| 1 Read order emails | Manual | Medium |
| 2 Copy into spreadsheet | Rule-based | High |
| 3 Create invoice | Rule-based | High |
| 4 Email invoice | Rule-based | High |
| 5 Chase late payers | Judgment | Low |
Automation Candidates: Steps 2 and 3 using a form or email-parser tool plus invoicing-tool templates (about 1.5 hours per week, or 6 hours a month). Step 4 with scheduled sending (about 0.5 hours per week, or 2 hours a month). Total about 8 hours a month.
Trade-offs: Parsers can misread unusual orders, so keep a weekly spot-check of 5 invoices. Keep step 5 manual, since tone with clients matters.
First Build: Automate step 4 first, with a scheduled send. It is small and easy to undo.
```

---

## 💡 Tips

- Time one actual pass of the task for accurate estimates.
- Name the tools you already pay for.
- Start with the smallest automation.

---

## ⚠️ Limitations

- It cannot test or build the automation.
- Savings are rough estimates.
- Tool capabilities change, so verify before buying.

---

## 🔗 Related skills

- 🗂️ [Knowledge Base Organizer](../knowledge-base-organizer/README.md) — Designs a folder, tag and naming system for personal or team notes
- 🏔️ [Quarterly Planning Facilitator](../quarterly-planning-facilitator/README.md) — Guides a quarterly review and plan with themes, bets and trade-offs
- 📥 [Inbox Triage Helper](../inbox-triage-helper/README.md) — Sorts emails into reply, delegate, schedule or archive with draft replies

---

<div align="center">

[⬅️ Back to Productivity skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
