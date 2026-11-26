# Contributing to SkillShelf Labs

Thank you for helping. Whether you are an expert or this is your first pull request, you are welcome here. This guide walks you through adding a skill step by step.

## Ways to contribute

- Add a new skill (beginner-friendly or advanced)
- Improve an existing skill (clearer wording, better examples)
- Fix typos or broken links
- Translate a skill or guide into another language
- Add an entry to the [Gotchas](gotchas/README.md)

Look for issues labeled `good first issue`.

## Add a skill in 6 steps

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
5. **Fill in** `SKILL.md` and `README.md`. Test it on a real example and paste the real output.
6. **Commit, push, and open a Pull Request**:
   ```bash
   git add .
   git commit -m "Add meeting-notes-cleaner skill"
   git push origin add-my-skill-name
   ```
   Then click "Compare & pull request" on GitHub.

Also add your skill to the table in the category's `README.md`.

## Skill checklist

- [ ] One clear job
- [ ] `SKILL.md` has `name` and `description` in the header
- [ ] `README.md` has what it does, how to use it, and an example
- [ ] Level is set: Beginner, Intermediate, or Advanced
- [ ] Tested with a real example
- [ ] No private data, API keys, or copyrighted text
- [ ] Added to the category README

## Not accepted

- Skills meant for cheating, spam, harassment, or deception
- Skills that copy someone else's work without permission
- Anything that includes personal or private information

## Be kind

Be patient and welcoming to people at every level. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
