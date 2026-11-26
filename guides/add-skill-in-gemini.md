# ✨ Add a skill in Gemini

Two easy ways, starting from a skill's page in this repo — for example [Explain Like I'm New](../skills/learning/explain-like-im-new/README.md).

---

## Method 1 — Paste the contents in a chat (fastest)

1. On the skill's page, open the raw `SKILL.md` link and copy the file's **contents**.
2. Open [gemini.google.com](https://gemini.google.com) and start a **new chat**.
3. Send it as your first message with one line on top:

   ```text
   For this conversation, follow these instructions exactly:

   (paste the SKILL.md contents)
   ```

4. Send your input.

## Method 2 — Make the skill a Gem (persistent, reusable)

Gems are Gemini's saved personas: a name, instructions, and optional files. A skill becomes a Gem you can summon any time.

1. Open [gemini.google.com](https://gemini.google.com) and go to **Gems** (in the sidebar / Settings area; if you do not see it, look under **Settings → Gems**).
2. Click **New Gem / Create Gem**.
3. Give it a name like "SkillShelf: Explain Like I'm New".
4. Paste the `SKILL.md` contents into the **instructions** field.
5. (Optional) Attach the `SKILL.md` file itself as a reference file.
6. Save. Start a chat with the Gem, then send your input.

One Gem per skill keeps instructions clean; a "SkillShelf: writing" Gem can hold a few writing skills at once if they do not conflict.

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| Gemini "accepts" the paste but drifts later | Re-paste the instructions, or continue in a new chat with the Gem. |
| No "Gems" entry visible | Availability varies by region/plan; Method 1 (paste in chat) needs nothing special. |
| Gem instructions too long for the field | Keep the whole `SKILL.md` as an attached reference file and paste a short version in the field. |

> [!TIP]
| Menus move over time. If "Gems" is not where this page says, check Settings first — the feature keeps its name.

---

[⬅️ All guides](README.md) · [🏠 SkillShelf Labs](../README.md)
