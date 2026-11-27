<div align="center">

# ⛓️ Workflows: Skills Working Together

**Step-by-step combos that chain two or three skills into one result.**

![Workflows](https://img.shields.io/badge/Documented%20workflows-8-blueviolet?style=for-the-badge)
![Skills](https://img.shields.io/badge/Any%20assistant-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

</div>

---

A single skill does one job well. A **workflow** chains skills so the output of one becomes the input of the next — this is Stage 5 of the [Roadmap](../roadmap/README.md), made concrete.

Each workflow below is a short guide: what it is for, which skills to load, the exact steps, and a sample run. You run everything in one chat (load the second skill as your next message), or in two chats with copy-paste between them.

## 📚 The workflows

| Workflow | Chain | Best at |
|----------|-------|---------|
| 📄 [Summarize, then Email](summarize-then-email.md) | Document Summarizer → Email Writer | Turning a long document into a sent message |
| 🎬 [Script to Video Prompt](script-to-video-prompt.md) | Video Script Writer → AI Video Prompt Builder | Turning one idea into generated clips |
| 🛡️ [Review Before Merge](review-before-merge.md) | Code Reviewer → Test Writer → Commit Message Writer | Shipping a change with confidence |
| 🐞 [Fix and Verify](fix-and-verify.md) | Explain an Error → Test Writer | Fixing a bug so it never comes back |
| 🗄️ [Clean, Chart, Tell](clean-chart-tell.md) | Data Cleaning Advisor → Chart Chooser → Data Storyteller | A messy table into a chart and a paragraph |
| 🎯 [STAR to Offer](star-to-offer.md) | STAR Story Builder → Cover Letter Writer → Interview Practice Coach | One job application, done properly |
| 🛠️ [Merge to Release](merge-to-release.md) | Changelog Generator → Release Notes Writer → Commit Message Writer | Shipping a version with readable notes |
| 📈 [Keyword to Landing Page](keyword-to-page.md) | Keyword Cluster Builder → Landing Page Copywriter → SEO Meta Writer | One product page, from intent down |

## 🧭 How to run a workflow

1. Open the workflow page and follow its steps.
2. Load the first skill (paste its raw link or attach its `SKILL.md`), do its step, keep the output.
3. Load the second skill in the same chat, hand it the output, and let it do its job.
4. Repeat once more for three-skill chains.

> [!TIP]
> In Claude you can upload both skills at once; in ChatGPT and Gemini, load the second skill as your next message. If your assistant loses the thread, paste the first output back under the second skill's instructions.

## ✍️ Write your own

A good workflow:

- Has a **name people can picture** ("Summarize, then Email", not "Workflow 2").
- Names the **skills in order**, each doing one job.
- Shows the **handoff**: exactly what passes from one step to the next.
- Includes a **short sample run** with real-looking input and output.

Follow [CONTRIBUTING.md](../CONTRIBUTING.md) and add your workflow under `workflows/`, then link it from this table.

---

<div align="center">

[🏠 Back to SkillShelf Labs](../README.md) · [🗺️ Roadmap](../roadmap/README.md) · [🤝 Contribute](../CONTRIBUTING.md)

</div>
