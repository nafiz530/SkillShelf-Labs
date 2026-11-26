<div align="center">

# ⚖️ Decision Helper

**Maps options and trade-offs honestly, scores them, and recommends one path.**

![Category](https://img.shields.io/badge/Category-Productivity-orange?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/decision-helper/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/decision-helper/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/productivity/decision-helper/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

A structured way through a decision you keep circling. The Decision Helper skill restates the decision and its deadline, lists your options (including "do nothing" when that is real), separates your criteria into must-haves (pass/fail) and nice-to-haves (weighted 1-3), and scores each option honestly — an option that fails a must-have gets a `-` and the failure is said out loud, not averaged away. Every option's key trade-off gets its own one-line summary, and the choice is marked as a one-way door (hard to reverse) or a two-way door (easy to reverse) — the single most useful fact in most decisions. It recommends one option with reasons and states what new fact would change the recommendation. Then it hands the decision back to you: scores are for thinking with, not for outsourcing to.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/decision-helper/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** describe the decision, your options, and what you care about. |

---

## 🧪 Example

**📨 Input**

```text
Decision: which job offer to take
Options: A) 30% more pay, 1-hour commute, fintech
         B) remote, current pay, small design agency
What I care about: salary above my current, growth,
                 time to keep learning on evenings
Deadline: both offers expire Friday.
```

**📬 Output**

```text
The decision: job A or job B by Friday.

Must-haves: salary above current (A ✓, B ✗) — note:
B fails this on pure pay but passes on total cost of
living difference (commute costs for A were not given,
flagged as a fact to check).

Scorecard (nice-to-haves, 1-3):
| Option | Growth | Learning | Balance | Passes must-have |
| A | 2 | 2 | 1 | pay ✓ (flag) |
| B | 3 | 3 | 3 | pay ✗ (flagged) |

Trade-offs:
A: more money, but 2 hours of your day belong to the road.
B: growth and evenings, but the raise is zero.

One-way or two-way door: mostly two-way — switching
jobs within 1-2 years is normal; the commute change
would be the hard part to undo if you take A and hate it.

Recommendation: B, unless A's total compensation beats
it by >15% after commute costs — you ranked growth and
learning time as top criteria, and B is simply stronger there.
What would change it: A offering remote or hybrid.

Your call: the numbers point one way; only you feel the
weight of them.
```

*(Example output from a real run; the salary flag shows the honest-unknowns rule.)*

---

## 💡 Tips

- List your real criteria in the paste; the scorecard is only as good as them.
- Say what happens if you do nothing — sometimes it is the best option and always a data point.
- For one-way doors (moving cities, leaving school), ask it to slow down and stress-test.

---

## ⚠️ Limitations

- Scores are structured thinking, not statistics; do not read decimals as precision.
- It is not legal, medical, or financial advice; it structures yours.

---

## 🔗 Related skills

- 📋 [Task Planner](../task-planner/README.md) — once the decision lands, plan the doing
- 📊 [Research Brief](../../business/research-brief/README.md) — when the decision needs facts first

---

<div align="center">

[⬅️ Back to Productivity skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
