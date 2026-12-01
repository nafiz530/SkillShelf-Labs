<div align="center">

# 🚧 Risk Register Builder

**Builds a risk register with likelihood, impact and mitigation.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/risk-register-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/risk-register-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/risk-register-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your project and get a risk register with each risk rated for likelihood and impact, scored, ranked and paired with a mitigation plan. It uses a simple 1 to 5 scale so the numbers are easy to challenge and adjust. Good for project kickoff, risk assessment, steering committee updates and project management coursework.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/risk-register-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the project, its deadline, team and dependencies, plus any worries you already have. |

---

## 🧪 Example

**📨 Input**

```text
We are moving our company website to a new platform in 3 months. One developer does most of the work. Hosting is set up by an outside vendor. We must keep our search ranking and not lose any pages.
```

**📬 Output**

```text
Risk Table: (score = likelihood x impact, scale 1 to 5)
| Risk | L | I | Score | Mitigation | Owner |
|---|---|---|---|---|---|
| Lead developer unavailable | 3 | 4 | 12 | Document setup; name a backup | PM |
| Vendor hosting delays | 4 | 3 | 12 | Set a delivery date in writing; weekly check-in | PM |
| Pages lost or links broken | 2 | 5 | 10 | Full URL list and redirect map before launch | Dev |
| Scope grows during build | 4 | 2 | 8 | Freeze the page list after week 2 | Sponsor |
Top Risks: Developer dependence and vendor delay tie at 12 because both could stall the whole plan. Lost pages are less likely but costly for search ranking.
Assumptions: No backup developer exists today; the vendor has not yet confirmed dates.
```

---

## 💡 Tips

- Mention dependencies on other teams or vendors.
- Share past problems on similar projects.
- Re-rate the scores with your team, then update.

---

## ⚠️ Limitations

- Ratings are estimates, not data.
- It cannot know risks you did not mention.
- It does not track risks over time.

---

## 🔗 Related skills

- 🔄 [Sprint Retro Facilitator](../sprint-retro-facilitator/README.md) — Runs a structured retro and turns feedback into clear actions
- 🧮 [RICE Roadmap Prioritizer](../rice-roadmap-prioritizer/README.md) — Scores and ranks features using RICE with stated assumptions
- 🔍 [Project Postmortem Analyst](../project-postmortem-analyst/README.md) — Reviews a finished project and extracts lessons and process changes

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
