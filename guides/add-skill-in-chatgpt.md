# 💬 Add a skill in ChatGPT

Three ways, from fastest to most powerful. All of them start from a skill's page in this repo — for example [Email Writer](../skills/writing/email-writer/README.md).

---

## Method 1 — Paste the contents in a chat (fastest)

1. On the skill's page, open the raw `SKILL.md` link and copy the file's **contents** (or download it and copy from your text editor).
2. Open ChatGPT and start a **new chat**.
3. Send it as your first message with one line on top:

   ```text
   For this chat, follow these instructions exactly:

   (paste the SKILL.md contents)
   ```

4. Send your input.

ChatGPT cannot fetch a raw URL the way Claude can, so paste the contents rather than the link.

## Method 2 — Put the skill in a Project (persistent, organized)

Projects keep instructions, files, and chats together — the closest thing ChatGPT has to a skill library.

1. In the ChatGPT sidebar, choose **Projects → New project** (the exact entry point varies slightly by plan and layout).
2. Open the project's settings: the **more-options menu (•••)**, then **Project settings** (or "Add instructions").
3. Paste the `SKILL.md` contents into the **instructions** box. These instructions apply to every chat in the project.
4. Optionally also **add the `SKILL.md` file** to the project's files, so it can be read verbatim.
5. Start a new chat **inside the project** and send your input.

Make one project per skill, or one "SkillShelf" project holding several skills' instructions — the latter works best when the skills do not conflict.

## Method 3 — Build it into a Custom GPT (shareable)

1. Go to **Explore GPTs → Create** (GPT builder).
2. In **Configure**, paste the `SKILL.md` contents into the **Instructions** field.
3. Name the GPT after the skill (e.g. "SkillShelf: Email Writer").
4. Save. You can now summon the skill any time, and share it with a link if you are on a plan that allows publishing.

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| ChatGPT fetched the raw link but replies vaguely | Some fetches return the page, not the file. Use Method 1 (paste contents) instead. |
| Instructions fade over a long chat | Re-paste the instructions, or continue in a fresh project chat. |
| Project instructions ignored | Instructions live only inside the project; check you started the chat in the project, not the main chat. |

> [!TIP]
> Menus move over time. If "Projects" or "Add instructions" is elsewhere on your layout, look near the chat list's "New" button — the feature keeps its name.

---

[⬅️ All guides](README.md) · [🏠 SkillShelf Labs](../README.md)
