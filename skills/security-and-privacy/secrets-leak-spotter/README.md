<div align="center">

# 🕵️ Secrets Leak Spotter

**Finds keys, tokens and passwords in pasted text and explains how to rotate them.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/secrets-leak-spotter/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/secrets-leak-spotter/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/secrets-leak-spotter/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste code, config files or logs and get a list of exposed API keys, access tokens, passwords and private keys, with every value masked. The skill labels how confident it is, then explains how to revoke and rotate each credential and clean up git history, logs and backups. It is useful before you commit, publish or share anything.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/secrets-leak-spotter/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the text to scan and say where you plan to share it. |

---

## 🧪 Example

**📨 Input**

```text
DB_HOST=db.internal.example
DB_PASSWORD=Tr0ub4dor-demo-99
PAYMENT_API_KEY=sk_live_EXAMPLE0123456789
APP_NAME=shop
SENTRY_DSN=your-dsn-here
```

**📬 Output**

```text
Found:
- DB_PASSWORD = "Tr0u...", Confirmed, a literal password.
- PAYMENT_API_KEY = "sk_l...", Confirmed, the "live" prefix suggests a production key.
- SENTRY_DSN = "your-dsn-here", not a secret, it is a placeholder.
Rotate Now:
1. Payment key: revoke it in the provider dashboard, create a new one, update the server, then redeploy.
2. Database: set a new password on the database, update the app, and check recent logins.
Clean Up: Check git history, CI logs, chat messages and backups. Deleting the line is not enough if it was committed.
Prevent: Keep values in environment variables or a secrets manager, add .env to .gitignore, and run a secret scanner before commits.
```

---

## 💡 Tips

- Rotate first, clean history second.
- Scan the whole file, not only the lines you suspect.
- Add a secret scanner to your commit hook.

---

## ⚠️ Limitations

- It can miss secrets in unusual formats or encoded text.
- It cannot revoke keys or check whether they are still active.
- Placeholders and test keys may be flagged by mistake.

---

## 🔗 Related skills

- 📦 [Dependency Vulnerability Triage](../dependency-vulnerability-triage/README.md) — Ranks reported package vulnerabilities by real risk and upgrade effort
- 🚨 [Incident Response Checklist](../incident-response-checklist/README.md) — Builds a calm first-hour checklist for a suspected security incident
- 📋 [Security Questionnaire Responder](../security-questionnaire-responder/README.md) — Drafts honest answers to vendor security questionnaires from your facts

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
