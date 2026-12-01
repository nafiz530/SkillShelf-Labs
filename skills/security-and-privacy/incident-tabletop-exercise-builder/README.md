<div align="center">

# 🎲 Incident Tabletop Exercise Builder

**Builds a tabletop exercise scenario to practice incident response.**

![Category](https://img.shields.io/badge/Category-Security%20%26%20Privacy-b91c1c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/incident-tabletop-exercise-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/incident-tabletop-exercise-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/incident-tabletop-exercise-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your organization and choose a scenario, and get a ready-to-run tabletop exercise for incident response. It includes objectives, a short fictional scenario, timed injects, role-based discussion questions and ways to measure success and record gaps. It is a cybersecurity tabletop exercise builder for ransomware, data leak, phishing and outage drills.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/incident-tabletop-exercise-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your organization, the scenario type, participants and session length. |

---

## 🧪 Example

**📨 Input**

```text
40-person online retailer. Ransomware scenario. 90 minutes. Participants - IT lead, CEO, support lead, a legal contact. We have a short backup policy but never tested it.
```

**📬 Output**

```text
Objectives: 1) Decide who leads and who is told in the first hour. 2) Test whether backups are known and usable. 3) Agree customer and legal messaging steps.
Scenario Setup: Monday 08:10 staff report files that will not open and a note demanding payment. The order site still loads but the admin panel is locked.
Injects:
| Minute | Inject |
|---|---|
| 0 | Ransom note found on two laptops |
| 20 | Support reports customers cannot see order history |
| 45 | IT finds the last backup is 9 days old |
| 65 | A journalist emails asking about a breach |
Discussion Questions: Who is incident lead? What do we shut down first? Who decides whether to contact authorities or insurers? What do we tell customers at minute 45?
Success Measures: Roles named within 10 minutes, backup age and restore time stated, a draft customer message written, and each gap logged with an owner and date.
Assumptions: Fictional details only, no real systems touched, no blame, 90 minutes including a 10-minute debrief.
```

---

## 💡 Tips

- Pick one scenario and run it well.
- Assign a note taker to capture gaps.
- Turn each gap into an action with an owner.

---

## ⚠️ Limitations

- Scenarios are fictional and simplified.
- It does not know your real systems or plan unless you share them.
- A human facilitator is needed to run the session.

---

## 🔗 Related skills

- 🔎 [Security Log Reader](../security-log-reader/README.md) — Reads pasted security logs and explains what looks unusual
- 📋 [Compliance Evidence Collector](../compliance-evidence-collector/README.md) — Lists the evidence an auditor will ask for and how to gather it
- 🏠 [Family Online Safety Plan](../family-online-safety-plan/README.md) — Builds a simple, age-fit online safety plan for a household

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
