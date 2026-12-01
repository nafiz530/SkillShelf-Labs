<div align="center">

# 📐 Market Sizing Estimator

**Estimates TAM, SAM and SOM step by step with stated assumptions.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/market-sizing-estimator/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/market-sizing-estimator/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/business/market-sizing-estimator/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give the skill your product, customer and location and it estimates the total addressable market (TAM), serviceable market (SAM) and obtainable market (SOM) step by step. Every number is shown with its formula, and each input is marked as given or assumed. You also get a sensitivity check showing how the answer changes if key assumptions move. It is useful for pitch decks, business plans, startup validation and class assignments.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/market-sizing-estimator/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your product, the customer, the place you will sell in, and any prices or counts you know. |

---

## 🧪 Example

**📨 Input**

```text
Mobile bike repair in one city of 1,200,000 people. Typical visit costs $45. Service area covers about 40% of riders.
```

**📬 Output**

```text
Assumptions: 18% of residents ride regularly (assumed); 2 repairs per rider per year (assumed); $45 per repair (given); service area 40% (given); 3% capture in year 2 (assumed).
TAM: 1,200,000 x 18% = 216,000 riders. 216,000 x 2 x $45 = $19.44M per year.
SAM: 216,000 x 40% = 86,400 riders. 86,400 x 2 x $45 = $7.78M per year.
SOM: 3% of SAM = $233,280 per year (about 2,592 riders).
Sensitivity: At 2% capture SOM is $155,520; at 5% it is $388,800. If ride rate is 12% instead of 18%, TAM falls to $12.96M. Verify the ride rate and repair frequency with local data.
```

---

## 💡 Tips

- Replace assumed numbers with local data when you can.
- Ask for a top-down check against the bottom-up figure.
- Use the SOM number for planning, not the TAM.

---

## ⚠️ Limitations

- It cannot look up current statistics.
- Results depend entirely on the assumptions.
- A big TAM does not prove demand.

---

## 🔗 Related skills

- 🚀 [Go-to-Market Planner](../go-to-market-planner/README.md) — Plans launch channels, messages, timeline and success metrics
- 📈 [Investor Pitch Outliner](../investor-pitch-outliner/README.md) — Outlines a pitch deck story with the key slide in each section
- 🎤 [Elevator Pitch Writer](../elevator-pitch-writer/README.md) — Writes a 30-second pitch for an idea, product or yourself

---

<div align="center">

[⬅️ Back to Business skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
