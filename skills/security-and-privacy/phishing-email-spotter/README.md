<div align="center">

# 🎣 Phishing Email Spotter

**Checks a pasted message for phishing signs and says what to do next.**

![Category](https://img.shields.io/badge/Category-Security%20%26%20Privacy-b91c1c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/phishing-email-spotter/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/phishing-email-spotter/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/phishing-email-spotter/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a suspicious email, SMS or chat message and get a quick phishing check. The skill looks for lookalike sender addresses, urgent threats, fake login links and requests for codes or payment, then gives a clear verdict and safe next steps. It is built for non-experts who want to know whether to click, reply, report or delete.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/phishing-email-spotter/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the full message, including the sender address, and say whether you clicked anything. |

---

## 🧪 Example

**📨 Input**

```text
From: security@examplebank-alerts.example
Subject: Account suspended in 24 hours
Dear Customer, we noticed unusual activity. Verify your identity now or your account will be closed: http://examplebank-verify.example/login
Enter your card number and the code we text you.
```

**📬 Output**

```text
Verdict: Likely phishing. It pressures you to act fast and asks for card details and a text code.
Red Flags:
- Sender domain "examplebank-alerts.example" is a lookalike, not the bank's own domain.
- Generic greeting ("Dear Customer") instead of your name.
- A 24-hour deadline and a threat to close the account.
- The link leads to "examplebank-verify.example", a different site from the bank.
- Asks for a card number and a text code, which real banks never request by email.
What To Do:
1. Do not click the link or reply. 2. Report it as phishing in your mail app, then delete it.
3. If you already entered details, call your bank now and ask to block the card.
Safe Check: Open the bank's app or type its address yourself, then look for alerts there.
```

---

## 💡 Tips

- Include the sender address and the visible link text.
- Say if you already clicked or typed anything in.
- When unsure, contact the company using a number from its official site.

---

## ⚠️ Limitations

- It cannot open links or inspect email headers.
- A convincing, targeted scam can still look normal in text.
- A verdict is a judgment from the pasted text, not a guarantee.

---

## 🔗 Related skills

- 🔑 [Password Hygiene Coach](../password-hygiene-coach/README.md) — Gives a simple plan for passwords, password managers and two-factor sign-in
- 🆘 [Account Recovery Checklist](../account-recovery-checklist/README.md) — Walks through securing accounts after a suspected hack or lost device
- 📦 [Dependency Vulnerability Triage](../dependency-vulnerability-triage/README.md) — Ranks reported package vulnerabilities by real risk and upgrade effort

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
