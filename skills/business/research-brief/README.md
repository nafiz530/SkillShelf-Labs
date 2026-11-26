<div align="center">

# 📊 Research Brief

**Compresses scattered research notes into a one-page brief with gaps and a next step.**

![Category](https://img.shields.io/badge/Category-Business-teal?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/research-brief/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/research-brief/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/business/research-brief/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

You did the reading; this makes it usable. Paste the scattered notes from your research — fragments, competitor prices, quotes, half-formed thoughts, a screenshot description, one number you scribbled — and the Research Brief skill compresses them into a one-page brief a teammate or a future-you can act on. It starts by restating the question the research was for (it asks if the notes do not say), groups findings into themes ordered by strength of evidence, keeps every real fact and figure with its source, and rates evidence honestly: primary, secondary, or hearsay, with undated items flagged. The split between "what we know" and "what we don't know" is drawn from what is actually in the notes — gaps are not filled by intuition — and the brief ends with one recommended next step plus the missing information that would change it.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/research-brief/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** paste your research notes, plus the question they were meant to answer. |

---

## 🧪 Example

**📨 Input**

```text
Question: where should we price tier 2?
Notes:
- Competitor A: $19/user/mo (their pricing page, last week)
- Competitor B: $24/user/mo (same page)
- Competitor C: $29 "team plan" — but seat minimum 5
- screenshot of A's pricing page on my desktop (took it in
  September?)
- someone said B's onboarding takes 2 weeks?? unverified
- our tier 1 is $9
```

**📬 Output**

```text
The question: where do we price tier 2?

What we know:
Pricing landscape:
- A: $19/user/mo — from their pricing page, seen last week
- B: $24/user/mo — from their pricing page, seen last week
- C: $29/user/mo, 5-seat minimum — from their pricing page,
  seen last week
Context:
- Our tier 1 is $9 (stated, ours).

What we don't know:
- Whether B's onboarding is really 2 weeks (unverified
  hearsay; the source said so)
- The date of the desktop screenshot vs the live page
- C's effective per-seat price at 5 seats is higher than
  headline; may not be comparable.

So what: the market clusters at $19-24 for unlimited-seat
team tiers with no minimum. C plays a different game.
Our $9 anchor makes a jump above $24 feel steep.

Recommended next step: price tier 2 between $19 and $24,
and first verify B's onboarding claim — if it is real, our
faster onboarding supports the upper end of that range.

What would change this: C's seat-minimum math (if teams
of 5 see a higher effective price, the cluster tightens),
or a tier-1→tier-2 upgrade conversion number we do not have.
```

*(Example output from a real run.)*

---

## 💡 Tips

- Say what the research is FOR (a decision, a paper, a purchase); the brief bends to it.
- Keep your sources' dates in the paste; undated evidence is the first thing to flag.
- If the brief cannot recommend, that is the output: say what to gather first.

---

## ⚠️ Limitations

- It organizes the notes you paste; it does not search the web or read the screenshot file.
- Conflicting notes both survive; you break the tie.

---

## 🔗 Related skills

- 🔬 [Research Workflow](../research-workflow/README.md) — the full pipeline version with an evidence table and confidence levels
- 📄 [Document Summarizer](../../writing/document-summarizer/README.md) — for one long document rather than scattered notes

---

<div align="center">

[⬅️ Back to Business skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
