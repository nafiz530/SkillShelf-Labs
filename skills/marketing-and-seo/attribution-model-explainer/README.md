<div align="center">

# 📊 Attribution Model Explainer

**Explains attribution models and which fits your marketing mix.**

![Category](https://img.shields.io/badge/Category-Marketing%20%26%20SEO-d946ef?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/attribution-model-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/attribution-model-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/marketing-and-seo/attribution-model-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

This skill explains marketing attribution models in plain English and shows how each one splits credit across a customer journey. It compares first-touch, last-touch, linear and position-based attribution with a worked example, explains the bias of each and recommends a fit for your marketing mix. It helps with channel budget decisions and analytics reporting.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/attribution-model-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your channels and one example customer journey with the sale value. |

---

## 🧪 Example

**📨 Input**

```text
Journey for one 100 sale: 1) Paid social ad, 2) Email newsletter, 3) Organic search, 4) Direct visit and purchase. We run social ads, email and SEO. Journeys usually take 2-3 weeks.
```

**📬 Output**

```text
Journey: Paid social, Email, Organic search, Direct. Sale value 100.
Credit Table:
| Channel | First-touch | Last-touch | Linear | Position-based |
|---|---|---|---|---|
| Paid social | 100 | 0 | 25 | 40 |
| Email | 0 | 0 | 25 | 10 |
| Organic search | 0 | 0 | 25 | 10 |
| Direct | 0 | 100 | 25 | 40 |
Model Biases: First-touch rewards awareness and hides nurturing. Last-touch rewards the final click, here Direct, and hides what created interest. Linear is fair but ignores impact. Position-based favors ends.
Recommendation: With a 2-3 week journey, use position-based as the default. Assumes you can track touches. Compare to last-touch for a quarter before shifting budget.
```

---

## 💡 Tips

- Use a real journey from your data.
- Compare two models over a full quarter.
- Remember some touches are not tracked.

---

## ⚠️ Limitations

- It cannot access your analytics data.
- Real attribution is limited by tracking gaps and privacy rules.
- It does not cover incrementality testing in depth.

---

## 🔗 Related skills

- 🧭 [Brand Positioning Builder](../brand-positioning-builder/README.md) — Builds a positioning statement with audience, promise and proof
- 🗓️ [Quarterly Marketing Planner](../quarterly-marketing-planner/README.md) — Builds a quarter plan with themes, channels, budget and metrics
- 📣 [Event Promo Post Writer](../event-promo-post-writer/README.md) — Writes promo posts for an event across several platforms

---

<div align="center">

[⬅️ Back to Marketing & SEO skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
