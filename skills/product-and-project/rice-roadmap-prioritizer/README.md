<div align="center">

# 🧮 RICE Roadmap Prioritizer

**Scores and ranks features using RICE with stated assumptions.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/rice-roadmap-prioritizer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/rice-roadmap-prioritizer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/rice-roadmap-prioritizer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give a list of features and get them scored and ranked using RICE (Reach, Impact, Confidence, Effort). The skill shows the math, labels every guess, and points out where low confidence could change the order. It is useful for product roadmap prioritization, backlog ranking, feature prioritization frameworks and explaining decisions to stakeholders.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/rice-roadmap-prioritizer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** List your features with any data on users reached, impact, confidence and effort. |

---

## 🧪 Example

**📨 Input**

```text
Quarter planning. Features:
Dark mode: 4000 users, small impact, 80% sure, 2 person-months
Bulk export: 600 users, big impact, 80% sure, 3 person-months
Onboarding checklist: about 3000 new users, medium impact, not very sure, 1.5 person-months
```

**📬 Output**

```text
RICE Table: (score = R x I x C / E)
| Feature | Reach | Impact | Conf. | Effort | Score |
|---|---|---|---|---|---|
| Onboarding checklist | 3000 | 1 | 70%* | 1.5 | 1400 |
| Dark mode | 4000 | 0.5 | 80% | 2 | 800 |
| Bulk export | 600 | 2 | 80% | 3 | 320 |
Ranking: 1. Onboarding checklist, 2. Dark mode, 3. Bulk export.
Assumptions: *Confidence 70% is my estimate for not very sure. Impact mapped as small = 0.5, medium = 1, big = 2. Reach is per quarter.
Caveats: The top score rests on the weakest confidence, so validate with a quick user test. Bulk export may still matter for a few large accounts that reach does not capture.
```

---

## 💡 Tips

- Use the same time period for every reach number.
- Give effort in the same unit for all items.
- Re-run with new data after discovery work.

---

## ⚠️ Limitations

- Scores are only as good as your estimates.
- RICE ignores strategy fit and dependencies.
- It cannot find real reach numbers for you.

---

## 🔗 Related skills

- 🚧 [Risk Register Builder](../risk-register-builder/README.md) — Builds a risk register with likelihood, impact and mitigation
- 📡 [Stakeholder Communication Planner](../stakeholder-communication-planner/README.md) — Maps stakeholders and plans who hears what, when and how
- 🚦 [Release Readiness Reviewer](../release-readiness-reviewer/README.md) — Checks a release against a readiness list and gives a go or no-go

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
