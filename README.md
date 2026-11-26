<div align="center">

# 📚 SkillShelf Labs

### Ready-to-use AI skills for everyone: engineers, creators, students, and teams.

![License](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)
![Skills](https://img.shields.io/badge/Starter%20skills-5-blue?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-ff69b4?style=for-the-badge)

[📖 Wiki](https://github.com/nafiz530/SkillShelf-Labs/wiki) · [🗂️ Categories](#-categories) · [⭐ Starter skills](#-starter-skills) · [🗺️ Roadmap](roadmap/README.md) · [🪤 Gotchas](gotchas/README.md) · [🤝 Contribute](CONTRIBUTING.md)

</div>

---

SkillShelf Labs is a free, open-source library of AI skills: small, reusable instruction packs that make an AI assistant (Claude, ChatGPT, Gemini and others) do one job well, every time. Whether you are writing your first prompt or building production workflows, pick a skill, add it to your chat, and get consistent results in minutes.

> [!TIP]
> **New to skills?** Start with the [Roadmap](roadmap/README.md), then try [Explain an Error](skills/coding/explain-error/README.md).
> **Already experienced?** Browse the [categories](#-categories), remix a skill, and [contribute your own](CONTRIBUTING.md).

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
| **1️⃣** | Browse the [categories](#-categories) and open a skill's page. |
| **2️⃣** | **Download the `SKILL.md` file and add it in the chat, _or_ copy the skill's raw link and paste it in the chat.** Every skill page has its link ready to copy. In Claude, you can also upload the folder as a skill. |
| **3️⃣** | Give the AI your input, following the "How to use" section on that skill's page. |

> [!NOTE]
> A skill's raw link looks like this:
> `https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/<category>/<skill-name>/SKILL.md`

## 🗂️ Categories

| | Category | What's inside |
|:-:|----------|---------------|
| 💻 | [Coding](skills/coding/README.md) | Explain errors, write READMEs, review code, work with Git |
| ✍️ | [Writing](skills/writing/README.md) | Summaries, emails, rewriting, proofreading |
| 🎓 | [Learning](skills/learning/README.md) | Study plans, simple explanations, quizzes |
| ⚡ | [Productivity](skills/productivity/README.md) | Meeting notes, task planning, decision helpers |
| 🎬 | [Video & Media](skills/video-and-media/README.md) | Video scripts, AI video prompts, image prompts |
| 💼 | [Business](skills/business/README.md) | Product descriptions, research briefs, simple strategy |

## ⭐ Starter skills

<!-- SKILLS:START -->
| Skill | Category | Level | Get it |
|-------|----------|:-----:|:------:|
| 🐞 [Explain an Error](skills/coding/explain-error/README.md) | Coding | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/explain-error/SKILL.md) |
| 📝 [README Writer](skills/coding/readme-writer/README.md) | Coding | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/readme-writer/SKILL.md) |
| 🎥 [AI Video Prompt Builder](skills/video-and-media/ai-video-prompt-builder/README.md) | Video & Media | ![Intermediate](https://img.shields.io/badge/Intermediate-orange) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/ai-video-prompt-builder/SKILL.md) |
| 🎙️ [Video Script Writer](skills/video-and-media/video-script-writer/README.md) | Video & Media | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/video-script-writer/SKILL.md) |
| 📄 [Document Summarizer](skills/writing/document-summarizer/README.md) | Writing | ![Beginner](https://img.shields.io/badge/Beginner-brightgreen) | [📥 SKILL.md](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/document-summarizer/SKILL.md) |
<!-- SKILLS:END -->

More are coming. Advanced skills (code review, test generation, research workflows, multi-step pipelines) are especially welcome.

## 🧭 Also in this repo

| | Resource | Description |
|:-:|----------|-------------|
| 📖 | [Wiki](https://github.com/nafiz530/SkillShelf-Labs/wiki) | The full guide, FAQ, and glossary |
| 🗺️ | [Roadmap](roadmap/README.md) | A path from using your first skill to writing and sharing your own |
| 🪤 | [Gotchas](gotchas/README.md) | Common mistakes with prompting, Git, and debugging, with fixes |
| 🤝 | [Contributing](CONTRIBUTING.md) | Add a skill and make your open-source pull request |
| 🧱 | [Skill template](templates/SKILL_TEMPLATE/README.md) | Copy this to start a new skill |

## 🤝 Contribute

You do not need to be an expert. If you have a prompt or workflow that works well for you, turn it into a skill. Read [CONTRIBUTING.md](CONTRIBUTING.md); it takes about 10 minutes. Look for issues labeled `good first issue`.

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
