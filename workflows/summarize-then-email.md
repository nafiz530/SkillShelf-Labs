# 📄 Summarize, then Email

**Chain: Document Summarizer → Email Writer.** Turn a long document into a short message the right person actually reads.

| | |
|:-|-:|
| **Skills** | [Document Summarizer](../skills/writing/document-summarizer/README.md) → [Email Writer](../skills/writing/email-writer/README.md) |
| **Best at** | Sending your manager, teacher, or client the short version of something long |
| **Time** | ~3 minutes plus your review |

---

## What it is for

You have a 10-page report, a long thread, or a policy PDF — and a busy person who needs to know what matters in it today. One skill turns the document into its key points; the second turns those key points into an email with a subject line and one ask.

## Steps

1. **Load the Document Summarizer skill.**

   Paste its raw link or attach its `SKILL.md`:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/document-summarizer/SKILL.md
   ```

2. **Paste your document** and say who the summary is for ("for my manager, under one minute of reading"). Keep the output — it is the input for step 4.

3. **Load the Email Writer skill** in the same chat (paste its raw link or attach its `SKILL.md`):

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/email-writer/SKILL.md
   ```

4. **Hand it the summary**, plus who the email is for and the one thing you want to happen ("send this to my manager; she should approve the budget line by Friday").

5. **Review before sending:** the email must contain only facts that were in the original document (via the summary), and any `[check this]` marks are resolved.

## Sample run

**Input (step 2):** a 4-page rollout plan; summary asked for a 30-second version for the manager.

**Summary (step 2 output, abridged):**

> **In one sentence:** The vendor switch is approved pending final sign-off on the January timeline.
> **Key points:** cost drops 12%, two-week freeze in January, team needs training hours.
> **Next steps:** sign-off by Friday, book training.

**Handoff (step 4):** "Turn this into an email to my manager asking for the Friday sign-off."

**Output (step 4):**

> Subject: Vendor switch needs your Friday sign-off
>
> Hi Priya,
>
> The vendor switch plan is finished: cost drops 12%, with a two-week freeze in January and training booked. It needs your sign-off by Friday to keep the timeline.
>
> Can you approve the Friday sign-off, or flag anything to change first?
>
> Thanks,
> Sam

## Tips

- Ask the summarizer for "the version my manager would forward", then let the Email Writer do the sending shape.
- If the email comes out longer than the summary, tighten: that means the chain duplicated content.
- Two documents? Summarize each first, then one email over both summaries.

---

[⬅️ All workflows](README.md) · [🏠 SkillShelf Labs](../README.md)
