<div align="center">

# 🪤 Gotchas: Common Mistakes and Fixes

**Short, practical fixes that save time at every level.**

[🤖 Prompting](#-prompting-and-ai) · [🐙 Git & GitHub](#-git-and-github) · [🐍 Python](#-python) · [🔍 Debugging](#-debugging)

</div>

---

Have one to add? See [CONTRIBUTING.md](../CONTRIBUTING.md).

## 🤖 Prompting and AI

| ❌ Mistake | ✅ Fix |
|-----------|--------|
| Asking vague questions ("make this better") | Say what "better" means: shorter, friendlier, simpler, more formal |
| Pasting a huge input with no instruction | Put the instruction first, then the input |
| Trusting every answer | Check facts, numbers, links, and code before using them |
| Starting a new chat for every small fix | Reply in the same chat: "Make it shorter" or "Fix only the second paragraph" |
| Never giving an example | Show one example of the output you want |
| Sharing secrets (API keys, passwords, private data) | Remove or replace them before pasting anything |
| Expecting the AI to know your recent events or private files | Paste the relevant text yourself |

## 🐙 Git and GitHub

| ❌ Mistake | ✅ Fix |
|-----------|--------|
| Committing API keys or `.env` files | Add them to `.gitignore` before the first commit. If already pushed, revoke the key immediately |
| Working directly on `main` | Create a branch: `git checkout -b my-change` |
| Vague commit messages ("update") | Say what changed: `Fix typo in setup guide` |
| Panic after a merge conflict | Open the file, keep the right lines, remove the `<<<<<<<` markers, then `git add` and commit |
| `git push` rejected | Run `git pull` first, resolve any conflicts, then push again |
| Forgetting a `.gitignore` | Use a template for your language from [github.com/github/gitignore](https://github.com/github/gitignore) |

## 🐍 Python

| ❌ Mistake | ✅ Fix |
|-----------|--------|
| Installing packages globally | Use a virtual environment: `python -m venv .venv` |
| Not reading the last line of an error | The last line usually names the real problem. Read it first |
| Copy-pasting code you don't understand | Ask the AI to explain it line by line before running it |

## 🔍 Debugging

| ❌ Mistake | ✅ Fix |
|-----------|--------|
| Changing many things at once | Change one thing, test, repeat |
| Not searching the exact error message | Paste the exact message into a search engine or an AI |
| Skipping the minimal example | Shrink the problem to the smallest code that still fails |

> [!TIP]
> Stuck on an error right now? Try the [Explain an Error](../skills/coding/explain-error/README.md) skill.

---

<div align="center">

[🏠 Back to SkillShelf Labs](../README.md) · [🗺️ Roadmap](../roadmap/README.md) · [🤝 Contribute](../CONTRIBUTING.md)

</div>
