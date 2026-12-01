<div align="center">

# 🗺️ Threat Model Sketcher

**Maps assets, entry points and threats for a system using a simple STRIDE pass.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/threat-model-sketcher/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/threat-model-sketcher/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/threat-model-sketcher/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a system and get a lightweight threat model using the STRIDE method. The skill lists your assets and entry points, walks through spoofing, tampering, repudiation, information disclosure, denial of service and privilege escalation, and ranks the threats. You get prioritized mitigations with trade-offs and a clear list of assumptions to confirm.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/threat-model-sketcher/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the system's parts, the data it holds, who uses it and how they sign in. |

---

## 🧪 Example

**📨 Input**

```text
A mobile app for booking dog walkers. Users sign in with an SMS code. The app talks to a cloud REST API and a Postgres database. Payments go through a third-party provider. Walkers upload job photos to object storage.
```

**📬 Output**

```text
Assets: Customer addresses and phone numbers, booking records, payment tokens, walker photos, service availability.
Entry Points: Mobile app, REST API, SMS login flow, object storage URLs, admin dashboard, payment webhooks.
Threats (STRIDE):
| Threat | Category | Rating |
| Attacker takes over account via SIM swap or code guessing | Spoofing | High |
| Booking IDs changed in API calls to read others' data | Information disclosure | High |
| Public photo links expose home interiors | Information disclosure | Medium |
| Fake payment webhook marks bookings paid | Tampering | Medium |
| Flood of SMS code requests | Denial of service | Medium |
Top Mitigations: 1. Check ownership on every API call (low effort). 2. Rate-limit SMS codes and add a second factor for sensitive actions. 3. Use short-lived signed photo URLs. 4. Verify webhook signatures.
Assumptions: The admin dashboard needs a login; the database is not public; the payment provider stores card data.
```

---

## 💡 Tips

- Draw a quick box diagram first and describe it in words.
- Say what the worst outcome would be.
- Revisit the model whenever you add a new integration.

---

## ⚠️ Limitations

- It only knows what you describe, so hidden components stay hidden.
- Ratings are judgment calls, not measured risk.
- It does not replace a formal review for regulated systems.

---

## 🔗 Related skills

- 🚨 [Incident Response Checklist](../incident-response-checklist/README.md) — Builds a calm first-hour checklist for a suspected security incident
- 📋 [Security Questionnaire Responder](../security-questionnaire-responder/README.md) — Drafts honest answers to vendor security questionnaires from your facts
- 🔑 [Password Hygiene Coach](../password-hygiene-coach/README.md) — Gives a simple plan for passwords, password managers and two-factor sign-in

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
