# README Writer

> Writes a clear README for your project, with copyable install and run steps.

**Category:** Coding
**Level:** Beginner
**Designed for:** Claude, ChatGPT, Gemini and other AI assistants (tested on: add yours)

## What it does

Describe your project (or paste its code) and get a complete `README.md`. It marks anything it cannot know with `TODO:` instead of making things up.

## How to use

1. Copy the contents of [`SKILL.md`](SKILL.md) (or upload this folder as a skill in Claude).
2. Paste it at the start of a new chat.
3. Tell it what your project does, how to install it, and how to run it. Paste key code if you can.

## Example

> Illustrative example. Replace with a real, tested output when you improve this skill.

**Input**

```
A Python script that renames photos by date. Run with: python rename.py ./photos
Needs Python 3.10+. No other dependencies.
```

**Output (shape of a good answer)**

A README with a title, a one-line summary, a "Getting started" section with `python rename.py ./photos`, a short usage example, and `TODO:` markers for anything missing, such as the license.

## Tips

- Give the exact commands you use to run the project.
- Ask for a shorter version if you only need a quick README.

## Limitations

- It can only document what you tell it or show it.
- Review the commands before publishing.
