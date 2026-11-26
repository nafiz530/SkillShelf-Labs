# 🤖 Add a skill in Claude

Three ways, from fastest to most powerful. All of them start from a skill's page in this repo — for example [Explain an Error](../skills/coding/explain-error/README.md).

---

## Method 1 — Paste the link (fastest, works on every plan)

1. On the skill's page, find the "Get this skill" box and copy the **raw link**.
2. Open [claude.ai](https://claude.ai) and start a **new chat**.
3. Paste the link as your **first message**. Claude fetches the `SKILL.md` instructions.
4. Send your input (paste the error, the code, the document — whatever the skill asks for).

## Method 2 — Attach the file (works offline, no link needed)

1. Download `SKILL.md` from the skill's page: open the raw link, then **right-click → Save as…** (or `Ctrl/Cmd + S`).
2. In a new Claude chat, attach the file with the **+ / paperclip** button.
3. Send a message like: "Follow the instructions in this file."
4. Send your input.

## Method 3 — Upload the skill (persistent, reusable every day)

Claude supports reusable skills in the chat app. One-time setup:

1. In Claude, open **Settings → Capabilities** and make sure the file/code execution capability ("Create and edit files" / code execution) is enabled — skills depend on it. Team/Enterprise accounts: an admin may need to enable it under Organization settings → Plugins & skills.
2. Go to **Customize → Skills** (or Settings → Profile → Capabilities → Skills, depending on layout).
3. Click **+ / Create skill → Upload a skill**.
4. Zip the skill folder (the one containing `SKILL.md`) and upload the `.zip`.
5. Toggle the skill on. It now appears whenever a task needs it, and you can switch it off any time.

> [!TIP]
> Menus move over time. If you do not see "Skills" under Customize or Settings → Capabilities, look for "Plugins & skills" — skills, connectors, and plugins share one directory now.

## Using Claude Code or the API?

- **Claude Code:** drop the skill folder into `.claude/skills/<skill-name>/` in your project, with the `SKILL.md` inside.
- **API:** the skills format here (a folder with a `SKILL.md` and YAML front matter) follows the same shape Anthropic's Agent Skills use, so a skill from this repo can be adapted directly.

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| Claude ignores the pasted link | Paste the link again and add: "Follow the instructions at that link for this chat." |
| No "Upload a skill" button | Check Settings → Capabilities for code execution / file creation being enabled; re-check the Skills menu location. |
| Skill runs once, then "forgets" | Skills loaded by link live in that chat only. For persistence, use Method 3, or start each new chat with the link. |

---

[⬅️ All guides](README.md) · [🏠 SkillShelf Labs](../README.md)
