# Security Policy

## Supported versions

SkillShelf Labs ships skills as text; there is no runtime software here. The latest `main` branch is the supported version.

| Version | Supported |
| ------- | --------- |
| `main`  | ✅ |
| older tags | ❌ — update to the latest instead |

## Reporting a vulnerability

Please do not open a public issue for security problems.

1. Open the repository on GitHub → **Security** tab.
2. Use **Report a vulnerability** (GitHub's private advisory form).
3. Include: what you found, where (which file or page), and how you found it.

You should get a response within a week. Please give us a reasonable window to fix and publish before any public disclosure.

## Scope notes

- A skill that instructs an AI to produce harmful, deceptive, or dangerous output counts as a security issue.
- Secrets, keys, and private data must never appear in skills or issues; if you find some committed, report privately **and do not paste the values back**.
- Broken links, typos, and wrong examples are regular issues, not security reports — use the normal issue templates.

## When you use a skill

A skill is a text instruction file you choose to load. Review what a `SKILL.md` asks the assistant to do before pasting it anywhere sensitive, the same way you would read a script before running it.
