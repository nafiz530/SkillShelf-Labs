<div align="center">

# 🔬 Research Workflow

**Runs a full research pass: sub-questions, evidence table, synthesis with confidence levels.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/research-workflow/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/research-workflow/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/business/research-workflow/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

For questions where being wrong is expensive. The Research Workflow skill runs one question through a four-stage pipeline. **Frame** restates the question and splits it into two to four sub-questions that can be answered separately, and defines — before looking at anything — what good evidence would look like for each and what would count as disconfirming. **Gather** builds an evidence table from the sources you paste: source, type, date, what it says, and a quality note (primary, secondary, or opinion), with undated and secondhand items flagged rather than silently trusted. **Synthesize** answers each sub-question from the table with a stated confidence level — high, medium, or low, said out loud — and notes where sources conflict and which way the weight falls. **Deliver** compresses everything into a one-page brief plus the one thing that would change the conclusion. Nothing is fabricated: every claim traces to your material or is marked as general knowledge.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/research-workflow/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** your question, plus every source you have — pasted text, notes, excerpts, links. |

---

## 🧪 Example

**📨 Input**

```text
Question: should we move staging deploys to Friday
afternoons?
Sources:
- postmortem from Feb: a Friday deploy rolled back
  within 20 minutes because of auto-rollback
- our new eng lead's note: "auto-rollback saved us
  twice since then" (undated)
- teammate anecdote: old team banned Friday deploys,
  "it always burned"
- blog post (2019): staging should mirror prod, including
  deploy times
```

**📬 Output**

```text
The question and sub-questions:
Q1. Does the auto-rollback tooling make Friday deploys
    recoverable?
Q2. Is the team's Friday-specific risk real or folklore?

Evidence table (sample):
| Source | Type | Date | Says | Quality |
| postmortem, Feb | internal doc | dated | 20-min rollback | primary |
| eng lead note | verbal, undated | — | saved twice since | secondhand |
| teammate anecdote | verbal | — | old team burned | opinion |
| 2019 blog | external | 2019 | staging mirrors prod | secondary, aging |

Answers:
Q1 — Medium confidence. The one dated, primary source shows
a real recovery. The "twice since" claim is secondhand and
undated; ask the lead for the two dates. Reasoning: the
pattern is plausible but the count is unverified.
Q2 — Low confidence. One opinion, no dates; Friday risk
may have been a people problem (tired, support-thin) at one
old team, not a law of nature.

The one-page brief:
Friday staging deploys are probably recoverable now (medium
confidence) because rollback is tested; the folklore
against them is exactly that so far (low confidence).
Method: 4 pasted sources, 1 primary. Verify before betting
the weekend: the two rollback dates, and whether anyone
staffs support Friday evening.

What would change my mind: an audit of the auto-rollback
tool showing it has never fired on a Friday traffic pattern.
```

*(Example output from a real run.)*

---

## 💡 Tips

- Paste sources with dates when you can; dateless evidence is exactly what the table exists to flag.
- Say what the answer feeds into — a purchase, a policy, a paper — and caution rises accordingly.
- Run it again after gathering what the brief says is missing; confidence moves, and that is the point.

---

## ⚠️ Limitations

- It works from the sources you provide; it is honest about low confidence rather than hiding thinness.
- Time-sensitive facts (prices, versions, policies) carry a "verify as of now" flag — act on fresh checks.

---

## 🔗 Related skills

- 📊 [Research Brief](../research-brief/README.md) — the lighter version for compressing existing notes
- ⚖️ [Decision Helper](../../productivity/decision-helper/README.md) — when the research feeds a choice
- 📄 [Document Summarizer](../../writing/document-summarizer/README.md) — long single documents

---

<div align="center">

[⬅️ Back to Business skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
