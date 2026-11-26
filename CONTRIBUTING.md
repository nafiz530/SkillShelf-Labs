# Contributing to SkillShelf Labs

Thank you for helping. Whether you are an expert or this is your first pull request, you are welcome here. This guide walks you through adding a skill step by step.

## Ways to contribute

- Add a new skill (beginner-friendly or advanced)
- Improve an existing skill (clearer wording, better examples)
- Fix typos or broken links
- Translate a skill or guide into another language
- Add an entry to the [Gotchas](gotchas/README.md)

Look for issues labeled `good first issue`.

## Add a skill in 7 steps

1. **Fork** this repository (button at the top right of GitHub).
2. **Clone** your fork:
   ```bash
   git clone https://github.com/YOUR-USERNAME/SkillShelf-Labs.git
   cd SkillShelf-Labs
   ```
3. **Create a branch**:
   ```bash
   git checkout -b add-my-skill-name
   ```
4. **Copy the template** into the right category:
   ```bash
   cp -r templates/SKILL_TEMPLATE skills/<category>/<your-skill-name>
   ```
   Use lowercase and hyphens for the folder name, like `meeting-notes-cleaner`.
5. **Fill in** `SKILL.md` and `README.md`. Replace the raw link in the README's "Get this skill" section with your skill's own. Test it on a real example and paste the real output.
6. **Run the checks** (Python 3 only, nothing to install):
   ```bash
   python scripts/validate_skills.py   # checks front matter and the raw link
   python scripts/build_index.py       # adds your skill to the category and main tables
   ```
7. **Commit, push, and open a Pull Request**:
   ```bash
   git add .
   git commit -m "Add meeting-notes-cleaner skill"
   git push origin add-my-skill-name
   ```
   Then click "Compare & pull request" on GitHub.

The skill tables in the main README and the category README are generated from each skill's README (title, one-line summary in bold, and Level badge), so you do not edit them by hand. The same checks run automatically on every pull request.

## Skill checklist

- [ ] One clear job
- [ ] `SKILL.md` has `name` and `description` in the header
- [ ] `README.md` has what it does, how to use it, and an example
- [ ] `README.md` has the **"Get this skill"** section with the skill's raw link (`https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/<category>/<skill-name>/SKILL.md`)
- [ ] Level is set: Beginner, Intermediate, or Advanced
- [ ] Tested with a real example
- [ ] No private data, API keys, or copyrighted text
- [ ] `python scripts/validate_skills.py` and `python scripts/build_index.py` both pass

## Not accepted

- Skills meant for cheating, spam, harassment, or deception
- Skills that copy someone else's work without permission
- Anything that includes personal or private information

## Be kind

Be patient and welcoming to people at every level. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
