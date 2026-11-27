# Contributing to SkillShelf Labs

Thank you for helping. Whether you are an expert or this is your first pull request, you are welcome here. This guide walks you through adding a skill step by step.

## Ways to contribute

- Add a new skill (beginner-friendly or advanced)
- Improve an existing skill (clearer wording, better examples)
- Document a [workflow](workflows/README.md) (a chain of skills)
- Fix typos or broken links
- Improve the [guides](guides/README.md) or wiki content
- Add an entry to the [Gotchas](gotchas/README.md)

Look for issues labeled `good first issue`, or browse the [ready-to-post idea list](community/good-first-issues.md).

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
4. **Scaffold the skill folder** (recommended — it pre-fills every link, so the most common mistakes cannot happen):
   ```bash
   python scripts/new_skill.py <category> <your-skill-name> --level Beginner
   ```
   Categories: `coding`, `writing`, `learning`, `productivity`, `video-and-media`, `business`.
   The old way also works: copy the template with `cp -r templates/SKILL_TEMPLATE skills/<category>/<your-skill-name>` and fix the raw link by hand.
   Use lowercase and hyphens for the folder name, like `meeting-notes-cleaner`.
5. **Fill in** `SKILL.md` and `README.md`. Follow the richer template: keep the "If the input is unclear" and "Example" sections. **Test it on a real example and paste the real input and output into the README's Example section** — read [Write a great skill](guides/write-a-great-skill.md) for the quality bar and the testing checklist. Add "Related skills" links to 2-3 neighboring skills.
6. **Run the checks** (Python 3 only, nothing to install):
   ```bash
   python scripts/validate_skills.py   # checks front matter and the raw link
   python scripts/build_index.py       # updates the tables, catalog.json and the gallery site
   python scripts/skill_tests.py check # quality tests; then: python scripts/skill_tests.py cases
   ```
7. **Commit, push, and open a Pull Request**:
   ```bash
   git add .
   git commit -m "Add meeting-notes-cleaner skill"
   git push origin add-my-skill-name
   ```
   Then click "Compare & pull request" on GitHub.

The skill tables in the main README and the category READMEs, `catalog.json`, and the gallery site's data are all generated from each skill's README (title, one-line summary in bold, and Level badge), so you never edit them by hand. The same checks run automatically on every pull request, plus markdown lint and a `SKILL.md` size check.

## Document a workflow

Chains of skills live in [workflows/](workflows/README.md). A good workflow page names the skills in order, shows exactly what passes from one step to the next, and includes a short sample run. Copy an existing workflow page (start with [Fix and Verify](workflows/fix-and-verify.md)) and add yours to the table in `workflows/README.md`.

## Skill checklist

- [ ] One clear job
- [ ] `SKILL.md` has `name` (same as the folder name) and `description`
- [ ] `SKILL.md` has "If the input is unclear" and "Example" sections
- [ ] `README.md` has what it does, how to use it, and a real example
- [ ] `README.md` has the **"Get this skill"** section with the skill's raw link (`https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/<category>/<skill-name>/SKILL.md`)
- [ ] Level is set: Beginner, Intermediate, or Advanced
- [ ] "Related skills" links to 2-3 skills that pair up
- [ ] Tested with a real example
- [ ] No private data, API keys, or copyrighted text
- [ ] `python scripts/validate_skills.py`, `python scripts/build_index.py`, `python scripts/check_sizes.py`, and `python scripts/skill_tests.py check` all pass

## Not accepted

- Skills meant for cheating, spam, harassment, or deception
- Skills that copy someone else's work without permission
- Anything that includes personal or private information

## After your PR is merged

Pull requests get labeled automatically by the files they touch, and merged PRs roll into the next drafted release note. Add yourself to the repo's [contributors page](https://github.com/nafiz530/SkillShelf-Labs/graphs/contributors) simply by contributing — and if you want to say hi, [Discussions](community/discussions-setup.md) is open (categories: Announcements, Ideas, Show & Tell, Q&A, General).

## Be kind

Be patient and welcoming to people at every level. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Problems with security go through [SECURITY.md](SECURITY.md), not issues.
