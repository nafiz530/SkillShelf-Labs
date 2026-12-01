<div align="center">

# 🔎 Security Log Reader

**Reads pasted security logs and explains what looks unusual.**

![Category](https://img.shields.io/badge/Category-Security%20%26%20Privacy-b91c1c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/security-log-reader/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/security-log-reader/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/security-log-reader/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste authentication, firewall, web server or application logs and get a plain-language reading of what looks unusual. It spots patterns like brute-force login attempts, logins at odd hours, new IP addresses and privilege escalation, separates them from normal noise, and suggests concrete checks. It is a beginner-friendly security log analysis helper that explains what the evidence shows.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/security-log-reader/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the log lines and say what system they come from and the time range. |

---

## 🧪 Example

**📨 Input**

```text
Nov 28 02:14:01 sshd Failed password for root from 203.0.113.45
Nov 28 02:14:03 sshd Failed password for root from 203.0.113.45
Nov 28 02:14:05 sshd Failed password for admin from 203.0.113.45
Nov 28 02:14:09 sshd Failed password for ubuntu from 203.0.113.45
Nov 28 02:15:40 sshd Accepted password for deploy from 198.51.100.7
Nov 28 02:16:02 sudo deploy : COMMAND=/bin/bash
```

**📬 Output**

```text
Summary: Four failed SSH logins in 8 seconds from one address, then a successful login for deploy from a different address and a root shell via sudo.
Unusual Events:
1) 203.0.113.45 tried root, admin and ubuntu quickly - typical automated guessing.
2) deploy logged in by password at 02:15:40, about 90 seconds later, from 198.51.100.7, at night. A new address and password login are worth confirming.
3) deploy opened a root shell with sudo at 02:16:02.
Likely Benign: The failed attempts alone are common internet noise if none succeeded for those users; none did here.
Suggested Checks: Ask the deploy owner whether they logged in at that time. Check whether 198.51.100.7 is a known office or VPN address. Review commands run after 02:16. Consider key-only SSH and blocking repeated failures.
Confidence: Moderate. The two groups may be unrelated, and no commands after the shell are shown.
```

---

## 💡 Tips

- Include lines before and after the odd ones.
- Tell it which IP addresses and users are expected.
- Redact personal data and secrets first.

---

## ⚠️ Limitations

- It sees only the lines you paste.
- Logs can be forged or incomplete.
- It cannot confirm whether an incident actually occurred.

---

## 🔗 Related skills

- 🔑 [Password Policy Writer](../password-policy-writer/README.md) — Drafts a clear password and access policy for a small team
- 🎲 [Incident Tabletop Exercise Builder](../incident-tabletop-exercise-builder/README.md) — Builds a tabletop exercise scenario to practice incident response
- 🔐 [Two-Factor Setup Guide](../two-factor-setup-guide/README.md) — Walks through turning on two-factor sign-in for key accounts

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
