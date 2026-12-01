<div align="center">

# 💲 Pricing Experiment Planner

**Plans a pricing test with groups, metrics and risks.**

![Category](https://img.shields.io/badge/Category-Business-teal?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/pricing-experiment-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/pricing-experiment-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/business/pricing-experiment-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

This skill plans a pricing experiment, often called an A/B price test. It writes a clear hypothesis, defines control and test groups, picks revenue per visitor and guardrail metrics, and calculates the break-even conversion for the new price. It also lists risks such as noise and fairness, and sets a decision rule for keeping, reverting or extending. Helpful for subscription pricing, SaaS pricing and ecommerce price testing.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/pricing-experiment-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Tell it your product, current price, test price, weekly traffic and conversion rate. |

---

## 🧪 Example

**📨 Input**

```text
Our note app costs 8 a month. We want to test 10 a month. About 300 new visitors a week, 5% convert to paid. Monthly plan only, cancel anytime.
```

**📬 Output**

```text
Hypothesis: Raising the price from 8 to 10 will increase revenue per visitor without a large drop in conversion.
Test Groups: Control stays at 8. Variant sees 10. Random 50/50 split of new visitors only; existing customers keep their price. Run 4 weeks, about 600 visitors per group.
Metrics: Primary is revenue per visitor. Control is 5% x 8 = 0.40. The variant breaks even at 0.40 / 10 = 4.0% conversion. Guardrails are paid conversion and cancellations in the first month.
Risks: Small samples are noisy. Visitors may compare prices across devices. Launches or holidays can distort results.
Decision Rule: Keep 10 if revenue per visitor is above 0.40 and cancellations do not rise. Revert if conversion falls below 4%. Extend 2 weeks if results are close.
Informational only, not financial advice. Check local pricing and consumer rules.
```

---

## 💡 Tips

- Change only one thing at a time, the price.
- Run the test long enough to cover a full weekly cycle.
- Decide the success rule before you see results.

---

## ⚠️ Limitations

- Small traffic makes results unreliable.
- It does not do formal statistical power calculations.
- Informational only; legal and fairness rules vary by place.

---

## 🔗 Related skills

- 🏗️ [Operating Model Designer](../operating-model-designer/README.md) — Designs how a small business delivers value across people, process and tools
- 😖 [Customer Pain Point Lister](../customer-pain-point-lister/README.md) — Lists and ranks customer pain points from notes or reviews
- 🧪 [Value Proposition Tester](../value-proposition-tester/README.md) — Tests a value proposition against customer needs and alternatives

---

<div align="center">

[⬅️ Back to Business skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
