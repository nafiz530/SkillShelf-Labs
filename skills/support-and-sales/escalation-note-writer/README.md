<div align="center">

# 🚨 Escalation Note Writer

**Writes an escalation note with facts, impact and what was tried.**

![Category](https://img.shields.io/badge/Category-Support%20%26%20Sales-ea580c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/escalation-note-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/escalation-note-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/support-and-sales/escalation-note-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a support ticket history and get a clear escalation note with a summary, impact, timeline, steps already tried and a specific ask. It prevents back-and-forth by putting everything the next team needs in one place. It is a support ticket escalation and handoff note writer for helpdesk and customer success teams.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/escalation-note-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the ticket history, account tier, error messages and deadline. |

---

## 🧪 Example

**📨 Input**

```text
Customer: Northwind Co (fictional), Business plan, 40 users. Since Tuesday morning CSV export shows Error 500. Tuesday I asked them to clear cache - no change. Wednesday I reproduced on a test account. Restarting the export job did not help. They run payroll reports on Friday.
```

**📬 Output**

```text
Summary: CSV export returns Error 500 for a Business plan customer since Tuesday; deadline is Friday.
Impact: 40 users at Northwind Co cannot export reports; payroll reporting on Friday is at risk.
Timeline:
- Tuesday: first report of Error 500 on export.
- Tuesday: customer cleared cache, no change.
- Wednesday: reproduced on a test account.
- Wednesday: restarted the export job, no change.
What Was Tried: Cache clear (failed), reproduced on test account (confirmed), export job restart (failed).
Ask: Engineering to investigate the export service and reply within 4 hours, so the customer has time before Friday.
```

---

## 💡 Tips

- Include exact error text.
- State the customer deadline.
- Name the team you need and a response time.

---

## ⚠️ Limitations

- It cannot verify facts in the ticket.
- It cannot judge technical root cause.
- Long ticket threads may lose small details.

---

## 🔗 Related skills

- 🌴 [Out-of-Office Message Writer](../out-of-office-message-writer/README.md) — Writes clear out-of-office replies with a backup contact
- 📋 [Satisfaction Survey Writer](../satisfaction-survey-writer/README.md) — Writes a short customer satisfaction survey with fair questions
- 📈 [Upsell Email Writer](../upsell-email-writer/README.md) — Writes a helpful upgrade email that respects the customer

---

<div align="center">

[⬅️ Back to Support & Sales skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
