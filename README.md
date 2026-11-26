# SkillShelf Labs

**Ready-to-use AI skills for everyone: engineers, creators, students, and teams.**

SkillShelf Labs is a free, open-source library of AI skills: small, reusable instruction packs that make an AI assistant (Claude, ChatGPT, Gemini and others) do one job well, every time. Whether you are writing your first prompt or building production workflows, pick a skill, copy it, and get consistent results in minutes.

> New to skills? Start with the [Roadmap](roadmap/README.md), then try [Explain an Error](skills/coding/explain-error/README.md).
> Already experienced? Browse the [categories](#categories), remix a skill, and [contribute your own](CONTRIBUTING.md).

[Wiki](https://github.com/nafiz530/SkillShelf-Labs/wiki) · [Contribute](CONTRIBUTING.md) · [Roadmap](roadmap/README.md) · [Gotchas](gotchas/README.md)

---

## What is an "AI skill"?

A skill is a reusable set of instructions for one specific task, for example "turn this messy text into a clean summary" or "explain this error message and how to fix it."

Instead of rewriting a prompt every time, you use a skill that has already been written, tested, and improved by the community.

Each skill contains:

| File | Purpose |
|------|---------|
| `SKILL.md` | The actual instructions you give to the AI |
| `README.md` | What it does, how to use it, example input and output |

## Who is it for?

- **Developers and engineers** who want repeatable workflows for reviews, debugging, docs, and tests
- **Creators and marketers** who want scripts, prompts, and content that stay on brand
- **Students and learners** who want clear explanations and study help
- **Founders and teams** who want shared, consistent AI workflows
- **Anyone curious about AI** who wants good results without a steep learning curve

Every skill is labeled **Beginner**, **Intermediate**, or **Advanced** so you can find the right fit.

## How to use a skill (3 steps)

1. Browse the [categories](#categories) and open a skill's folder.
2. Copy the contents of `SKILL.md`. In Claude, you can also upload the folder as a skill. In other assistants, paste it at the start of a chat.
3. Give the AI your input, following the "How to use" section in that skill's README.

## Categories

| Category | What's inside |
|----------|---------------|
| [Coding](skills/coding/README.md) | Explain errors, write READMEs, review code, work with Git |
| [Writing](skills/writing/README.md) | Summaries, emails, rewriting, proofreading |
| [Learning](skills/learning/README.md) | Study plans, simple explanations, quizzes |
| [Productivity](skills/productivity/README.md) | Meeting notes, task planning, decision helpers |
| [Video & Media](skills/video-and-media/README.md) | Video scripts, AI video prompts, image prompts |
| [Business](skills/business/README.md) | Product descriptions, research briefs, simple strategy |

## Starter skills

| Skill | Category | Level |
|-------|----------|-------|
| [Explain an Error](skills/coding/explain-error/README.md) | Coding | Beginner |
| [README Writer](skills/coding/readme-writer/README.md) | Coding | Beginner |
| [Document Summarizer](skills/writing/document-summarizer/README.md) | Writing | Beginner |
| [Video Script Writer](skills/video-and-media/video-script-writer/README.md) | Video & Media | Beginner |
| [AI Video Prompt Builder](skills/video-and-media/ai-video-prompt-builder/README.md) | Video & Media | Intermediate |

More are coming. Advanced skills (code review, test generation, research workflows, multi-step pipelines) are especially welcome.

## Also in this repo

- [Wiki](https://github.com/nafiz530/SkillShelf-Labs/wiki): the full guide, FAQ, and glossary
- [Roadmap](roadmap/README.md): a path from using your first skill to writing and sharing your own
- [Gotchas](gotchas/README.md): common mistakes with prompting, Git, and debugging, with fixes
- [Contributing](CONTRIBUTING.md): add a skill and make your open-source pull request
- [Skill template](templates/SKILL_TEMPLATE/README.md): copy this to start a new skill

## Contribute

You do not need to be an expert. If you have a prompt or workflow that works well for you, turn it into a skill. Read [CONTRIBUTING.md](CONTRIBUTING.md); it takes about 10 minutes. Look for issues labeled `good first issue`.

## Quality rules

Every skill in SkillShelf Labs must:

- Be tested on at least one real example (with the output shown)
- Do **one** job clearly
- Explain itself in plain language
- Avoid anything harmful, deceptive, or copyrighted

## License

[MIT](LICENSE). Use, remix, and share freely.

---

If SkillShelf Labs helped you, give it a star so others can find it.
