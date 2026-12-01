<div align="center">

# ❓ FAQ Schema Writer

**Writes FAQ content plus valid FAQ structured data markup.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/faq-schema-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/faq-schema-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/marketing-and-seo/faq-schema-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give the skill your page topic and real facts and it writes helpful FAQ questions and answers plus matching FAQPage JSON-LD structured data. The markup is ready to paste into your page. It reminds you that the visible text must match the markup and that rich results are never guaranteed. It is useful for SEO, schema markup, product pages, service pages and help centers.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/marketing-and-seo/faq-schema-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the page topic, real customer questions and the facts the answers must use. |

---

## 🧪 Example

**📨 Input**

```text
Page: Green Wheel bike repair. Facts: open Mon-Sat 9am-6pm; basic tune-up takes 1 day; walk-ins welcome.
```

**📬 Output**

```text
FAQ content:
Q: When is Green Wheel open? A: We are open Monday to Saturday, 9am to 6pm.
Q: How long does a basic tune-up take? A: A basic tune-up usually takes one day. Walk-ins are welcome.
JSON-LD: <script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"When is Green Wheel open?","acceptedAnswer":{"@type":"Answer","text":"We are open Monday to Saturday, 9am to 6pm."}},{"@type":"Question","name":"How long does a basic tune-up take?","acceptedAnswer":{"@type":"Answer","text":"A basic tune-up usually takes one day. Walk-ins are welcome."}}]}</script>
Check: Make sure the same Q&A text is visible on the page. Test with a structured data testing tool. Rich results are decided by the search engine and are not guaranteed.
```

---

## 💡 Tips

- Use real customer questions from email or chat.
- Put the same text on the page that is in the markup.
- Test the markup with a validator before publishing.

---

## ⚠️ Limitations

- It cannot confirm your facts or test the live page.
- Search engines decide whether to show rich results.
- Policies change, so keep answers up to date.

---

## 🔗 Related skills

- 🗣️ [Brand Voice Guide Builder](../brand-voice-guide-builder/README.md) — Defines a brand's voice with do and don't examples
- 🕳️ [Content Gap Analyzer](../content-gap-analyzer/README.md) — Compares your content to competitors and lists the topics you are missing
- 🧪 [Campaign Post-Mortem Analyst](../campaign-post-mortem-analyst/README.md) — Reviews campaign results and writes what worked, failed and to test next

---

<div align="center">

[⬅️ Back to Marketing & SEO skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
