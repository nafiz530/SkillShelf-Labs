<div align="center">

# 🔎 Keyword Intent Classifier

**Labels keywords by search intent and maps them to page types.**

![Category](https://img.shields.io/badge/Category-Marketing%20%26%20SEO-d946ef?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/keyword-intent-classifier/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/keyword-intent-classifier/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/marketing-and-seo/keyword-intent-classifier/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

This skill classifies keywords by search intent and maps them to page types. Paste a keyword list and a short description of your site, and you get a table showing whether each query is informational, commercial, transactional or navigational, plus the page that should target it. It helps with keyword research, content planning and site structure.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/keyword-intent-classifier/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your keyword list and a one-line description of your site. |

---

## 🧪 Example

**📨 Input**

```text
Site: online running shoe store. Keywords: how to choose running shoes, best running shoes for flat feet, buy trail running shoes, nike running shoes, running shoes size guide, running shoe store near me
```

**📬 Output**

```text
Keyword Table:
| Keyword | Intent | Page type |
|---|---|---|
| how to choose running shoes | Informational | Guide article |
| best running shoes for flat feet | Commercial | Comparison page |
| buy trail running shoes | Transactional | Category page |
| nike running shoes | Navigational | Brand category page |
| running shoes size guide | Informational | Help page |
| running shoe store near me | Transactional | Store locator page |
Groups: Guide article and size guide can link to each other.
Priorities: Buy trail running shoes and the flat-feet comparison have the strongest buying intent.
Ambiguous: nike running shoes may be navigational or commercial depending on whether you stock the brand.
```

---

## 💡 Tips

- Add volumes if you have them so priorities are better.
- List your existing pages to avoid duplicates.
- Check real search results to confirm the intent.

---

## ⚠️ Limitations

- It cannot see live search results or volumes.
- Intent can vary by region and over time.
- Large lists need to be done in batches.

---

## 🔗 Related skills

- ♻️ [Content Repurposing Planner](../content-repurposing-planner/README.md) — Turns one piece of content into a plan of formats and posts
- 🧭 [Brand Positioning Builder](../brand-positioning-builder/README.md) — Builds a positioning statement with audience, promise and proof
- 🗓️ [Quarterly Marketing Planner](../quarterly-marketing-planner/README.md) — Builds a quarter plan with themes, channels, budget and metrics

---

<div align="center">

[⬅️ Back to Marketing & SEO skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
