# ❓ FAQ

Questions people actually ask. For terms, see the [Glossary](Glossary.md).

## What exactly is a "skill"?

A small text file (`SKILL.md`) with structured instructions for one specific task — "explain this error", "write the commit message". You paste it (or its link) into a chat with an AI assistant, and it gets consistent results for that task. See [What is an AI skill?](https://github.com/nafiz530/SkillShelf-Labs#-what-is-an-ai-skill) in the README.

## Does it cost anything?

No. The skills are MIT-licensed text. You need an account with whichever AI assistant you use; some assistants have free tiers.

## Which assistants work with these skills?

Claude, ChatGPT, and Gemini are the tested trio; anything that reads pasted instructions works. Each assistant has a preferred way to load a skill — see the [guides](https://github.com/nafiz530/SkillShelf-Labs/tree/main/guides) for the exact clicks.

## Should I trust what the AI says after loading a skill?

For anything that matters: verify. Skills make output more consistent and more structured — they do not make the AI correct. Check numbers, dates, code, and claims before acting on them, especially anything the skill marks `(check this)` or low-confidence.

## What is a "raw link" and why does every page have one?

It is a URL that returns the plain text of `SKILL.md` (something like `https://raw.githubusercontent.com/.../SKILL.md`), instead of the GitHub web page around it. Claude and some tools can load the instructions straight from that link; other assistants prefer the file attached or its contents pasted. Every skill page has its raw link in a copy-ready box.

## The pasted link worked yesterday but the assistant ignored it today. Why?

A link in a chat is loaded for that chat only. Start a new chat and paste it again, or give the skill a persistent home (Claude's Skills, a ChatGPT Project, a Gemini Gem — see the [guides](https://github.com/nafiz530/SkillShelf-Labs/tree/main/guides)).

## A skill did something weird or wrong. What now?

1. Try the input again with more context (the skill's page usually says what context it wants).
2. Check the skill's "If the input is unclear" section — you may have hit the case it asks about.
3. If it still misbehaves, open an issue with the input and the output (remove private data first) — the repo has an issue template for exactly this.

## Can I use a skill at work / modify it / put it in my product?

Yes — the MIT license allows all three. Keep the license note when you redistribute, and do not resell the library as-is as your own product. Skills must never contain confidential data in the first place, so carrying them into work chats is your call, not a leak by design.

## How do I choose between two similar skills?

Read the taglines and the "What it does" sections; then check Levels: Beginner skills are safe and simple, Intermediate ones expect some context, Advanced ones are multi-step pipelines. When both fit, try each on the same real input and keep the output you prefer — that test takes one minute.

## I found a bug in a skill. Can I fix it?

Please do — improvements are as welcome as new skills. Fork, fix, test on the real input, then open a pull request; [CONTRIBUTING.md](https://github.com/nafiz530/SkillShelf-Labs/blob/main/CONTRIBUTING.md) walks you through it.

## Will skills become outdated?

The format (plain markdown instructions) ages well; specific tools mentioned inside a skill (a CLI, a model's parameter) age faster. The repo runs a weekly link check, and any skill that stops working gets an issue opened on it. Version notes live in the [CHANGELOG](https://github.com/nafiz530/SkillShelf-Labs/blob/main/CHANGELOG.md).

## How do I get my skill listed?

The same contributing path as a fix: fork, add, validate, pull request. `python scripts/new_skill.py <category> <name>` builds the folder with all links pre-filled, so the common link mistakes cannot happen.
