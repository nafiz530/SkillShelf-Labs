# SkillShelf

**Copy-paste AI skills for beginners. No prompt engineering needed.**

SkillShelf is a free, open-source shelf of ready-to-use AI skills: small instruction packs that make an AI assistant (Claude, ChatGPT, Gemini and others) do one job well, every time. Pick a skill, copy it, and get good results in under 5 minutes.

> New here? Start with the [Roadmap](roadmap/README.md), then try the [Explain an Error](skills/coding/explain-error/README.md) skill.

---

## What is an "AI skill"?

A skill is a reusable set of instructions for one specific task, for example "turn this messy text into a clean summary" or "explain this error message like I'm a beginner."

Instead of writing a new prompt every time, you use a skill that has already been written, tested, and improved by the community.

Each skill contains:

| File | Purpose |
|------|---------|
| `SKILL.md` | The actual instructions you give to the AI |
| `README.md` | What it does, how to use it, example input and output |

## How to use a skill (3 steps)

1. Browse the [categories](#categories) and open a skill's folder.
2. Copy the contents of `SKILL.md`. In Claude, you can also upload the folder as a skill. In other assistants, paste it at the start of a chat.
3. Give the AI your input, following the "How to use" section in that skill's README.

## Categories

| Category | What's inside |
|----------|---------------|
| [Coding](skills/coding/README.md) | Explain errors, write READMEs, review code, learn Git |
| [Writing](skills/writing/README.md) | Summaries, emails, rewriting, proofreading |
| [Learning](skills/learning/README.md) | Study plans, explain-like-I'm-new, quizzes |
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

## Also in this repo

- [Roadmap](roadmap/README.md): a path from using your first skill to writing your own
- [Gotchas](gotchas/README.md): common beginner mistakes with Git, prompting, and AI, with fixes
- [Contributing](CONTRIBUTING.md): add your first skill and make your first open-source pull request
- [Skill template](templates/SKILL_TEMPLATE/README.md): copy this to start a new skill

## Contribute

You do not need to be an expert. If you have a prompt or workflow that works well for you, turn it into a skill. Read [CONTRIBUTING.md](CONTRIBUTING.md); it takes about 10 minutes. Look for issues labeled `good first issue`.

## Quality rules

Every skill in SkillShelf must:

- Be tested on at least one real example (with the output shown)
- Do **one** job clearly
- Explain itself in plain language
- Avoid anything harmful, deceptive, or copyrighted

## License

[MIT](LICENSE). Use, remix, and share freely.

---

If SkillShelf helped you, give it a star so other beginners can find it.
