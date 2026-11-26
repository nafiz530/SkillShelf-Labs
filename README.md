<div align="center">

<a href="https://nafiz530.github.io/SkillShelf-Labs/">
  <img src="assets/social-preview.png" alt="SkillShelf Labs: a free, open-source library of ready-to-use AI skills for Claude, ChatGPT, and Gemini" width="820">
</a>

# 📚 SkillShelf Labs

### Ready-to-use AI skills for everyone: engineers, creators, students, and teams.

![License](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)
![Skills](https://img.shields.io/badge/Skill%20library-28-blue?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-ff69b4?style=for-the-badge)

[🌐 Gallery](https://nafiz530.github.io/SkillShelf-Labs/) · [📖 Wiki](https://github.com/nafiz530/SkillShelf-Labs/wiki) · [🗂️ Categories](#-categories) · [⭐ Skill library](#-skill-library) · [⛓️ Workflows](workflows/README.md) · [🧭 Guides](guides/README.md) · [🗺️ Roadmap](roadmap/README.md) · [🪤 Gotchas](gotchas/README.md) · [🤝 Contribute](CONTRIBUTING.md)

</div>

---

SkillShelf Labs is a free, open-source library of AI skills: small, reusable instruction packs that make an AI assistant (Claude, ChatGPT, Gemini and others) do one job well, every time. Whether you are writing your first prompt or building production workflows, pick a skill, add it to your chat, and get consistent results in minutes.

> [!TIP]
> **New to skills?** Start with the [guides](guides/README.md) (how to add a skill in Claude, ChatGPT, or Gemini, with the exact clicks), then try [Explain an Error](skills/coding/explain-error/README.md).
> **Prefer to browse visually?** Open the [gallery site](https://nafiz530.github.io/SkillShelf-Labs/) — search, filter, and copy any skill's link in one click.

## 🧩 What is an "AI skill"?

A skill is a reusable set of instructions for one specific task, for example "turn this messy text into a clean summary" or "explain this error message and how to fix it."

Instead of rewriting a prompt every time, you use a skill that has already been written, tested, and improved by the community.

Each skill contains:

| File | Purpose |
|:----:|---------|
| 📄 `SKILL.md` | The actual instructions you give to the AI |
| 📘 `README.md` | What it does, how to use it, example input and output |

## 👥 Who is it for?

| | Audience | What they get |
|:-:|----------|---------------|
| 🧑‍💻 | **Developers and engineers** | Repeatable workflows for reviews, debugging, docs, and tests |
| 🎬 | **Creators and marketers** | Scripts, prompts, and content that stay on brand |
| 🎓 | **Students and learners** | Clear explanations and study help |
| 🚀 | **Founders and teams** | Shared, consistent AI workflows |
| 🌱 | **Anyone curious about AI** | Good results without a steep learning curve |

Every skill is labeled ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) ![Intermediate](https://img.shields.io/badge/Intermediate-orange) or ![Advanced](https://img.shields.io/badge/Advanced-red) so you can find the right fit.

## 🚀 How to use a skill (3 steps)

| Step | What to do |
|:----:|------------|
| **1️⃣** | Browse the [categories](#-categories), the [gallery site](https://nafiz530.github.io/SkillShelf-Labs/), or the [skill library table](#-skill-library) and open a skill's page. |
| **2️⃣** | **Download the `SKILL.md` file and add it in the chat, _or_ copy the skill's raw link and paste it in the chat.** Every skill page has its link ready to copy (the gallery's copy button does it in one click). In Claude, you can also upload the folder as a skill. |
| **3️⃣** | Give the AI your input, following the "How to use" section on that skill's page. |

> [!NOTE]
> A skill's raw link looks like this:
> `https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/<category>/<skill-name>/SKILL.md`
>
> Per-assistant walkthroughs (Claude, ChatGPT, Gemini) live in the [guides](guides/README.md).

## 🗂️ Categories

| | Category | Skills | What's inside |
|:-:|----------|:-----:|---------------|
| 💻 | [Coding](skills/coding/README.md) | 8 | Explain errors, write READMEs, review code, work with Git, write tests, decode regexes |
| ✍️ | [Writing](skills/writing/README.md) | 5 | Summaries, emails, rewriting, proofreading, headlines |
| 🎓 | [Learning](skills/learning/README.md) | 3 | Study plans, simple explanations, quizzes and flashcards |
| ⚡ | [Productivity](skills/productivity/README.md) | 4 | Meeting notes, task planning, decisions, weekly reviews |
| 🎬 | [Video & Media](skills/video-and-media/README.md) | 4 | Video scripts, AI video and image prompts, titles and descriptions |
| 💼 | [Business](skills/business/README.md) | 4 | Product descriptions, research briefs, customer replies, research pipelines |

## ⭐ Skill library

<!-- SKILLS:START -->
| Skill | Category | Level | Get it |
|-------|----------|:-----:|:------:|
| 💬 [Customer Reply Helper](skills/business/customer-reply-helper/README.md) | Business | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/customer-reply-helper/SKILL.md) |
| 🛒 [Product Description Writer](skills/business/product-description-writer/README.md) | Business | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/product-description-writer/SKILL.md) |
| 📊 [Research Brief](skills/business/research-brief/README.md) | Business | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/research-brief/SKILL.md) |
| 🔬 [Research Workflow](skills/business/research-workflow/README.md) | Business | ![Advanced](https://img.shields.io/badge/Advanced-red) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/research-workflow/SKILL.md) |
| ⛓️ [Code Review Pipeline](skills/coding/code-review-pipeline/README.md) | Coding | ![Advanced](https://img.shields.io/badge/Advanced-red) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-review-pipeline/SKILL.md) |
| 🔍 [Code Reviewer](skills/coding/code-reviewer/README.md) | Coding | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-reviewer/SKILL.md) |
| 🧾 [Commit Message Writer](skills/coding/commit-message-writer/README.md) | Coding | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/commit-message-writer/SKILL.md) |
| 🐞 [Explain an Error](skills/coding/explain-error/README.md) | Coding | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/explain-error/SKILL.md) |
| 🌿 [Git Helper](skills/coding/git-helper/README.md) | Coding | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/git-helper/SKILL.md) |
| 📝 [README Writer](skills/coding/readme-writer/README.md) | Coding | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/readme-writer/SKILL.md) |
| 🔎 [Regex Explainer](skills/coding/regex-explainer/README.md) | Coding | ![Advanced](https://img.shields.io/badge/Advanced-red) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/regex-explainer/SKILL.md) |
| 🧪 [Test Writer](skills/coding/test-writer/README.md) | Coding | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/test-writer/SKILL.md) |
| 💡 [Explain Like I'm New](skills/learning/explain-like-im-new/README.md) | Learning | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/learning/explain-like-im-new/SKILL.md) |
| 🃏 [Quiz & Flashcard Maker](skills/learning/quiz-flashcard-maker/README.md) | Learning | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/learning/quiz-flashcard-maker/SKILL.md) |
| 🗓️ [Study Plan Maker](skills/learning/study-plan-maker/README.md) | Learning | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/learning/study-plan-maker/SKILL.md) |
| ⚖️ [Decision Helper](skills/productivity/decision-helper/README.md) | Productivity | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/decision-helper/SKILL.md) |
| 🧹 [Meeting Notes Cleaner](skills/productivity/meeting-notes-cleaner/README.md) | Productivity | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/meeting-notes-cleaner/SKILL.md) |
| 📋 [Task Planner](skills/productivity/task-planner/README.md) | Productivity | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/task-planner/SKILL.md) |
| 🔄 [Weekly Review Workflow](skills/productivity/weekly-review-workflow/README.md) | Productivity | ![Advanced](https://img.shields.io/badge/Advanced-red) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/weekly-review-workflow/SKILL.md) |
| 🎥 [AI Video Prompt Builder](skills/video-and-media/ai-video-prompt-builder/README.md) | Video & Media | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/ai-video-prompt-builder/SKILL.md) |
| 🖼️ [Image Prompt Builder](skills/video-and-media/image-prompt-builder/README.md) | Video & Media | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/image-prompt-builder/SKILL.md) |
| 🎙️ [Video Script Writer](skills/video-and-media/video-script-writer/README.md) | Video & Media | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/video-script-writer/SKILL.md) |
| 🏷️ [Video Title & Description Writer](skills/video-and-media/video-title-writer/README.md) | Video & Media | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/video-title-writer/SKILL.md) |
| 📄 [Document Summarizer](skills/writing/document-summarizer/README.md) | Writing | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/document-summarizer/SKILL.md) |
| ✉️ [Email Writer](skills/writing/email-writer/README.md) | Writing | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/email-writer/SKILL.md) |
| 🗞️ [Headline Generator](skills/writing/headline-generator/README.md) | Writing | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/headline-generator/SKILL.md) |
| ✒️ [Proofreader](skills/writing/proofreader/README.md) | Writing | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/proofreader/SKILL.md) |
| 🎭 [Tone Rewriter](skills/writing/tone-rewriter/README.md) | Writing | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/tone-rewriter/SKILL.md) |
<!-- SKILLS:END -->

The library keeps growing — [ideas](community/good-first-issues.md) and [contributions](CONTRIBUTING.md) are welcome, and multi-step skills and skill chains are especially valued.

## ⛓️ Workflows: skills in sequence

Skills chain: one skill's output becomes the next skill's input. The [workflows folder](workflows/README.md) documents the tested combos:

- 📄 [Summarize, then Email](workflows/summarize-then-email.md) — Document Summarizer → Email Writer
- 🎬 [Script to Video Prompt](workflows/script-to-video-prompt.md) — Video Script Writer → AI Video Prompt Builder
- 🛡️ [Review Before Merge](workflows/review-before-merge.md) — Code Reviewer → Test Writer → Commit Message Writer
- 🐞 [Fix and Verify](workflows/fix-and-verify.md) — Explain an Error → Test Writer

## 🧭 Also in this repo

| | Resource | Description |
|:-:|----------|-------------|
| 🌐 | [Gallery site](https://nafiz530.github.io/SkillShelf-Labs/) | Search, filter, and copy skill links — built from the same data as the tables |
| 📦 | [catalog.json](catalog.json) | Machine-readable list of every skill, generated by `build_index.py` |
| 📖 | [Wiki](https://github.com/nafiz530/SkillShelf-Labs/wiki) | The full guide, FAQ, and glossary |
| 🧭 | [Guides](guides/README.md) | How to add a skill in Claude, ChatGPT, and Gemini, plus how to write a great skill |
| ⛓️ | [Workflows](workflows/README.md) | Documented skill chains you can run today |
| 🗺️ | [Roadmap](roadmap/README.md) | A path from using your first skill to writing and sharing your own |
| 🪤 | [Gotchas](gotchas/README.md) | Common mistakes with prompting, Git, and debugging, with fixes |
| 🧱 | [Skill template](templates/SKILL_TEMPLATE/README.md) | Copy this (or run `python scripts/new_skill.py`) to start a new skill |
| 🌱 | [Good first issues](community/good-first-issues.md) | Ready-to-post contribution ideas with a clear scope |
| 📜 | [Changelog](CHANGELOG.md) | What changed, version by version |

## 🤝 Contribute

You do not need to be an expert. If you have a prompt or workflow that works well for you, turn it into a skill — `python scripts/new_skill.py <category> <name>` scaffolds the folder with every link pre-filled. Read [CONTRIBUTING.md](CONTRIBUTING.md); it takes about 10 minutes. Look for issues labeled `good first issue`.

## 🧑‍🤝‍🧑 Contributors

SkillShelf Labs is built by its contributors. See everyone who has helped on the [contributors page](https://github.com/nafiz530/SkillShelf-Labs/graphs/contributors), and add yourself by opening a pull request.

## ✅ Quality rules

Every skill in SkillShelf Labs must:

- ✔️ Be tested on at least one real example (with the output shown)
- ✔️ Do **one** job clearly
- ✔️ Explain itself in plain language
- ✔️ Include its raw `SKILL.md` link on its README page
- ✔️ Avoid anything harmful, deceptive, or copyrighted

## 📜 License

[MIT](LICENSE). Use, remix, and share freely.

---

<div align="center">

**If SkillShelf Labs helped you, give it a ⭐ so others can find it.**

</div>
