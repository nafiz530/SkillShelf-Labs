<div align="center">

# 🎫 Ticket Summary Writer

**Summarizes a long ticket thread into a short handover.**

![Category](https://img.shields.io/badge/Category-Support%20%26%20Sales-ea580c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/ticket-summary-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/ticket-summary-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/support-and-sales/ticket-summary-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a long support ticket thread and get a short handover that anyone can read in half a minute. It pulls out the problem, what was already tried, the current status and the next action. It is helpful for shift changes, escalations and reassigning customer support tickets, and it saves agents from rereading every message.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/ticket-summary-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the full ticket thread in order. |

---

## 🧪 Example

**📨 Input**

```text
Customer (Dana) says Export to CSV gives a blank file since Monday. Agent 1 asked for browser; Chrome. Agent 1 had her clear cache, no change. Agent 2 reproduced with her account; works on a test account. Escalated to engineering Tuesday. Dana is annoyed, needs it for Friday's board report. We promised an update by Thursday.
```

**📬 Output**

```text
Issue: Dana's CSV export returns a blank file since Monday; works on a test account.
What Was Tried: Browser checked (Chrome). Cache cleared, no change. Reproduced on her account, so likely account-specific.
Current Status: Escalated to engineering on Tuesday; we are waiting on them. Customer is frustrated and needs the data for Friday.
Next Step: Support owner to chase engineering and update Dana by Thursday, with a manual export as backup if no fix.
```

---

## 💡 Tips

- Include dates on the messages.
- Say who is waiting on whom.
- Note any promised follow-up time.

---

## ⚠️ Limitations

- It only knows what is in the pasted thread.
- It cannot read attachments or screenshots.
- It cannot update your ticketing tool.

---

## 🔗 Related skills

- 👋 [Chat Greeting Writer](../chat-greeting-writer/README.md) — Writes friendly chat greetings and quick-reply sets
- 💬 [Support Tone Softener](../support-tone-softener/README.md) — Rewrites blunt support replies to be warm and clear
- 📈 [Customer Health Score Designer](../customer-health-score-designer/README.md) — Designs a customer health score with inputs and weights

---

<div align="center">

[⬅️ Back to Support & Sales skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
