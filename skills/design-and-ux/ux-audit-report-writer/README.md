<div align="center">

# 📊 UX Audit Report Writer

**Writes a prioritized UX audit with evidence and recommended fixes.**

![Category](https://img.shields.io/badge/Category-Design%20%26%20UX-db2777?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/ux-audit-report-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/ux-audit-report-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/design-and-ux/ux-audit-report-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your UX observations, analytics and review notes and get a prioritized UX audit report. Each finding includes evidence, severity, impact and a recommended fix with effort, followed by a ranked list of quick wins. Good for stakeholder reports, heuristic evaluation write-ups and product reviews.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/design-and-ux/ux-audit-report-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your findings, the method used, the product goals and any analytics numbers. |

---

## 🧪 Example

**📨 Input**

```text
Checkout audit notes. Analytics show 62% of users who reach the payment step leave. Observed: form has 14 fields incl. a required phone number; no guest checkout; error messages appear only at the top of the page after submit. Method: heuristic review plus analytics.
```

**📬 Output**

```text
Summary: Heuristic review plus analytics of the checkout. Headline finding is that the payment step loses 62% of users, driven by form length and weak error handling.

Findings:
1. High: 14 form fields with a required phone number. Evidence: form review; 62% drop-off. Affects all new buyers.
2. High: No guest checkout. Evidence: account creation required. Adds a barrier for first-time buyers.
3. Medium: Errors appear only at the top after submit. Evidence: observed behavior. Users must hunt for the faulty field.

Recommendations:
1. Cut to essential fields and make phone optional (Small).
2. Add guest checkout (Large).
3. Show inline errors next to fields with a clear fix (Medium).

Priorities: Quick wins are 1 and 3. Do 1 first, then 3, then 2.

Limits: No session recordings or user tests; causes are inferred from the review and need to be tested.
```

---

## 💡 Tips

- Include numbers where you have them.
- Group findings by flow.
- Validate top fixes with a test.

---

## ⚠️ Limitations

- It reports only what you provide.
- It cannot visit your product.
- Effort estimates are rough.

---

## 🔗 Related skills

- 🧪 [Usability Test Planner](../usability-test-planner/README.md) — Plans a usability test with tasks, scripts and success measures
- 🎨 [Color Palette Suggester](../color-palette-suggester/README.md) — Suggests accessible color palettes with roles and contrast notes
- 🖋️ [Logo Brief Writer](../logo-brief-writer/README.md) — Writes a clear logo brief a designer or AI tool can act on

---

<div align="center">

[⬅️ Back to Design & UX skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
