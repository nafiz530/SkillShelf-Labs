<div align="center">

# 🔄 API Key Rotation Planner

**Plans how to rotate keys safely without breaking services.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/api-key-rotation-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/api-key-rotation-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/api-key-rotation-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Plan a safe API key or secret rotation that does not break your services. You get an inventory of where the key is used, an ordered rotation sequence, checks to confirm the new key works and a rollback plan. It suits leaked keys, scheduled rotation and staff changes.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/api-key-rotation-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the key by name, where it is stored, what uses it and whether two keys can be active at once. |

---

## 🧪 Example

**📨 Input**

```text
Rotate PAYMENT_API_KEY. It's in our secrets manager and used by the API service, the billing worker and a nightly CI test job. The provider lets us have 2 active keys. Deploys take about 10 minutes.
```

**📬 Output**

```text
Key Inventory
- Secrets manager entry PAYMENT_API_KEY, read by the API service, billing worker and nightly CI job. Also search old config files and docs for copies.
Rotation Steps
1. Create a second key at the provider; keep the old one active.
2. Save it as a new version in the secrets manager.
3. Redeploy the API service, then the worker, then update the CI job.
4. Watch the provider's key usage page until the old key shows no calls for 24 hours.
5. Revoke the old key and delete stored copies.
Rollback Plan
- Before step 5, point a consumer back to the old version and redeploy.
Verify
- Provider logs show calls from the new key only, error rates are flat, and the nightly CI job passes once.
```

---

## 💡 Tips

- Use a placeholder name, never the key value.
- List every consumer, including scripts and CI.
- Pick a low-traffic time for risky steps.

---

## ⚠️ Limitations

- It cannot see your systems or find hidden copies.
- Provider features may differ from what it assumes.
- For a leaked key, rotate immediately and treat the plan as a guide.

---

## 🔗 Related skills

- 🧾 [Privacy Impact Quick Check](../privacy-impact-quick-check/README.md) — Screens a feature for personal-data risks and suggests safeguards
- 📝 [Security Awareness Quiz Maker](../security-awareness-quiz-maker/README.md) — Builds a short staff quiz on phishing, passwords and safe habits
- 🧱 [Zero Trust Roadmap Planner](../zero-trust-roadmap-planner/README.md) — Plans a staged move toward zero trust with quick wins first

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
