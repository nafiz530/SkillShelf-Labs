<div align="center">

# 🧪 A/B Test Result Reader

**Explains test results in plain words and says whether to ship.**

![Category](https://img.shields.io/badge/Category-Data%20%26%20Analytics-0e7490?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/ab-test-result-reader/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/ab-test-result-reader/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/ab-test-result-reader/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

A/B Test Result Reader explains your experiment results in plain words. Paste the visitors and conversions for each variant and it calculates conversion rate, lift, p-value and confidence interval, then tells you whether the winner is real and whether to ship. It is useful for website tests, email subject lines, pricing experiments and app features.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/ab-test-result-reader/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste visitors and conversions for variant A and B, plus how long the test ran. |

---

## 🧪 Example

**📨 Input**

```text
Checkout button test, ran 14 days.
A (control): 4,000 visitors, 200 purchases.
B (new button): 4,000 visitors, 248 purchases.
```

**📬 Output**

```text
Result in plain words: A converted at 5.0% and B at 6.2%. B is 1.2 points higher, a 24% relative lift.
Is it real? Yes, probably. Two-proportion z-test gives z = 2.33 and p = 0.02 (two-sided). The 95% interval for the true gain is about +0.2 to +2.2 points. That means B is very likely better, but the size of the gain is uncertain.
Recommendation: Ship B. The lift is plausible for a button change and the interval is above zero. Keep tracking conversion for two weeks after launch.
Caveats: Only 248 purchases, so the interval is wide. 14 days may miss weekly or monthly cycles. If you checked results daily and stopped when it looked good, the p-value is too optimistic. Check that revenue per order did not drop.
```

---

## 💡 Tips

- Include the planned sample size if you had one.
- Do not stop a test early because it looks good.
- Tell it the cost of being wrong to tune the advice.

---

## ⚠️ Limitations

- It assumes a clean random split it cannot verify.
- It handles simple conversion rates best, not complex metrics.
- It is informational and not a statistician's sign-off.

---

## 🔗 Related skills

- 📊 [Dashboard Planner](../dashboard-planner/README.md) — Plans which metrics, charts and filters a dashboard needs for its audience
- 🎯 [KPI Definition Writer](../kpi-definition-writer/README.md) — Defines each metric with formula, source, owner and caveats
- 📐 [Statistical Test Picker](../statistical-test-picker/README.md) — Chooses the right statistical test for the data and checks its assumptions

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
