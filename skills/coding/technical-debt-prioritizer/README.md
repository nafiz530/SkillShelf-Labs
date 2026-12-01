<div align="center">

# ⚖️ Technical Debt Prioritizer

**Ranks debt items by risk, cost and payoff into a practical paydown plan.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/technical-debt-prioritizer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/technical-debt-prioritizer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/technical-debt-prioritizer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

List your technical debt and get a ranked paydown plan based on risk, payoff and effort. It shows the scoring math, groups items into do now, schedule or leave, and explains the trade-offs so you can defend the order to your team or manager. Useful for sprint planning, refactoring backlogs and cleanup roadmaps.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/technical-debt-prioritizer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** List each debt item in one line and add team size and any upcoming deadlines. |

---

## 🧪 Example

**📨 Input**

```text
1) Database backups have never been restore-tested. 2) Web framework is two major versions behind. 3) Billing logic is copy-pasted in three services. Team of 4, release in 6 weeks.
```

**📬 Output**

```text
Scoring (priority = risk x payoff / effort):
| Item | Risk | Payoff | Effort | Priority |
| Restore-test backups | 5 | 5 | 2 | 12.5 |
| Deduplicate billing | 3 | 4 | 3 | 4.0 |
| Upgrade framework | 4 | 3 | 5 | 2.4 |
Order: 1) Restore-test backups - do now. 2) Deduplicate billing - schedule after the release. 3) Upgrade framework - schedule next quarter, in stages.
Rationale: untested backups are the one failure that could lose data, and the fix is cheap. Billing duplication keeps causing double fixes. The framework upgrade matters but is big and risky near a release.
Assumptions: effort is a 1-to-5 scale where 5 is about a month; scores are estimates. The billing cleanup makes the framework upgrade easier because there are fewer places to change.
```

---

## 💡 Tips

- Mention past incidents tied to each item.
- Give real effort estimates if you have them.
- Rerun the ranking after each quarter.

---

## ⚠️ Limitations

- Scores are judgment calls, not measurements.
- It does not know your codebase or team skills.
- It cannot see business priorities you do not state.

---

## 🔗 Related skills

- 🔀 [Concurrency Bug Hunter](../concurrency-bug-hunter/README.md) — Reviews code for race conditions, deadlocks and unsafe shared state
- 🏛️ [Architecture Decision Record Writer](../architecture-decision-record-writer/README.md) — Writes ADRs with context, options, trade-offs and the decision
- 🎨 [HTML and CSS Fixer](../html-and-css-fixer/README.md) — Finds why a page looks wrong and gives the smallest HTML or CSS fix

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
