# Changelog

All notable changes to SkillShelf Labs are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [SemVer](https://semver.org/): new skills and features bump the minor version, fixes and docs bump the patch.

## [Unreleased]

### Added

- GitHub Pages deployment workflow for the gallery site (`docs/`), with gallery data regenerated on every deploy
- Deep audit script (`scripts/deep_audit.py`) wired into CI: trigger phrasing, standard sections, real examples, and near-duplicate detection across all 600 skills
- Manual verification pass over ten flagship skills, recorded in `tests/manual-verification.md`

### Fixed

- The release-drafter workflow failed on every run: `config-name` takes a file name relative to `.github/`, not a path, so it looked for `.github/.github/release-drafter.yml`. The input is removed — the default resolves to the right file

### Planned

- Translations of the main README and guides (currently English only)
- Growing the newest shelves — data, career, marketing, teaching — with community skills
- More documented workflows

## [0.6.0] — 2026-11-29

### Added

- 123 more skills (477 to 600), 5 or 6 in each of the 22 categories, including more Beginner and Advanced skills for every shelf
- Eval cases for all 600 skills in `tests/eval-cases.json`

## [0.5.0] — 2026-11-29

### Added

- 200 more skills (277 to 477), spread across all 22 categories. Localization grows from 3 to 13 skills and Developer Extras from 6 to 16, and every other shelf gains 5 to 10 skills
- Eval cases for all 477 skills in `tests/eval-cases.json`

## [0.4.0] — 2026-11-28

### Added

- 200 new skills (77 to 277), 10 in each of 20 categories: Coding, DevOps & Cloud, Security & Privacy, AI & Prompting, Data & Analytics, Writing, Learning, Productivity, Business, Marketing & SEO, Career, Teaching, Creative & Story, Video & Media, Money & Admin, Health & Lifestyle, Documents, Design & UX, Product & Project, and Support & Sales
- Six new categories with their own pages, labels, labeler rules and gallery colors: DevOps & Cloud, Security & Privacy, AI & Prompting, Design & UX, Product & Project, Support & Sales
- Eval cases for all 277 skills in `tests/eval-cases.json`

### Fixed

- 31 skill descriptions (older and new) contained `: ` and were not valid YAML front matter, which strict parsers reject. They are now double-quoted, the validator and index builder read quoted values, and `skill_tests.py check` fails on the mistake

### Changed

- `build_index.py` now generates the root README's category table (between `CATEGORIES` markers) from the skills on disk, so counts can no longer drift
- The full skill table in the root README sits in a collapsed section
- Health, money, legal, tax and security skills say "informational only" in their descriptions and rules

## [0.3.1] — 2026-11-27

### Fixed

- The gallery's meta description said "28 skills"; it now says 77, and `build_index.py` keeps the skill and shelf counts on `docs/index.html` and `docs/about.html` in sync (and checks them in `--check` mode)
- The "Meet the Maker" badge row in the README had two broken badges and a malformed location badge; all are repaired
- Example outputs are now labeled "Illustrative example output" instead of "from a real run", so the claim matches what the examples are
- Two examples that echoed the maker's own details now use neutral ones

### Changed

- The maker profile (README, `ABOUT.md`, `assets/maker-card.svg`, and the gallery site) no longer lists school, class or city; it keeps name, role and country
- The root README's skill table is compact (no raw-link column; those links live on each skill page, in the gallery and in `catalog.json`), cutting the README from 36 KB to about 22 KB
- `catalog.json` entries now carry `tags` for search
- The beginner workout skill's description now says when to use it

### Added

- `scripts/skill_tests.py`: static quality tests for every skill (when-to-use description, rules, examples, no secrets or personal details), a generated `tests/eval-cases.json`, and an optional live `eval` command that runs each skill through the Anthropic API and checks the promised output headings
- CI now runs the skill tests and the eval-cases freshness check
- `tests/README.md` explains the tests

## [0.3.0] — 2026-11-27

### Added

- **The Wave 3 expansion: 10 new categories and 49 new skills (28 → 77, 16 shelves):**
  - Data & Analytics: SQL Query Explainer, Spreadsheet Formula Helper, Data Cleaning Advisor, Chart Chooser, Data Storyteller
  - Career & Job Hunt: Resume Bullet Rewriter, Cover Letter Writer, Interview Practice Coach, STAR Story Builder, LinkedIn About Writer, Cold Outreach Writer
  - Marketing & SEO: SEO Meta Writer, Landing Page Copywriter, Social Post Calendar Builder, Ad Copy A/B Tester, Email Subject Line Tester, Keyword Cluster Builder
  - Teaching & Education: Lesson Plan Maker, Rubric Builder, Homework Feedback Writer, Reading Level Adjuster, Syllabus Outliner
  - Developer Extras: API Reference Writer, Changelog Generator, Bug Repro Writer, Log Analyzer, Dependency Upgrade Advisor, Release Notes Writer
  - Creative & Story: Story Idea Generator, Character Voice Builder, Worldbuilding Questions, Poem Polisher, Plot Hole Detector
  - Money & Admin: Personal Budget Builder, Invoice Draft Writer, Price Quote Writer, Subscription Audit Helper, Bill Split Planner
  - Health & Lifestyle: Meal Prep Planner, Beginner Workout Builder, Habit System Builder, Travel Itinerary Planner
  - Documents & Legal-Lite: Terms Simplifier, Contract Red-Flag Scanner, Policy First Draft, Privacy Notice Writer
  - Localization: Translation Workflow, Glossary Builder, README Localizer
- **4 new workflows:** Clean-Chart-Tell, STAR to Offer, Merge to Release, Keyword to Landing Page (8 total under `workflows/`)
- **Tooling for the new shelves:** `build_index.py`, `validate_skills.py`, `new_skill.py`, the PR auto-labeler, and the gallery's category colors all recognize the 10 new categories
- **Founder presence:** a "Meet the Maker" section in the README with a designed profile card (`assets/maker-card.svg`), a new `ABOUT.md` profile page, a maker card on the gallery homepage, a full About page at `about.html`, and maker credit in both footers
- `roadmap/NEXT-CATEGORIES-SKILLS.md` — the expansion plan that this release executed

### Changed

- The root README's category table now lists all 16 shelves; the skill library table, `catalog.json`, and the gallery site regenerate from the same 77-skill index

## [0.2.0] — 2026-11-26

### Added

- **23 new skills (5 → 28), every category stocked:**
  - Coding: Code Reviewer, Commit Message Writer, Git Helper, Test Writer, Regex Explainer, and the advanced Code Review Pipeline (staged review with verdict)
  - Writing: Email Writer, Tone Rewriter, Proofreader, Headline Generator
  - Learning: Study Plan Maker, Explain Like I'm New, Quiz & Flashcard Maker
  - Productivity: Meeting Notes Cleaner, Task Planner, Decision Helper, and the advanced Weekly Review Workflow
  - Business: Product Description Writer, Research Brief, Customer Reply Helper, and the advanced Research Workflow
  - Video & Media: Image Prompt Builder, Video Title & Description Writer
- **Workflows:** 4 documented skill chains (Summarize→Email, Script→Video Prompt, Review Before Merge, Fix and Verify) under `workflows/`
- **Gallery site:** searchable GitHub Pages site (`docs/`) with category/level filters and one-click copy-link buttons
- **catalog.json:** machine-readable list of all skills, generated by `build_index.py`
- **Richer skill template:** "If the input is unclear" and "Example" sections; all skills retrofitted
- **Scaffolder:** `scripts/new_skill.py` creates a skill folder with every link pre-filled
- **Related skills** cross-links on every skill page
- **Guides:** add a skill in Claude, ChatGPT, and Gemini; "Write a great skill" with good/bad examples and a testing checklist
- **Wiki content:** FAQ, glossary, and prompt-patterns pages under `wiki/`, ready to import
- **Community files:** SECURITY.md, SUPPORT.md, CODEOWNERS, discussions setup, and 10 ready-to-post good-first-issues
- **Automation:** markdown lint, SKILL.md size check, PR auto-labeling by category, release-drafter, and a weekly link-check report
- README banner, stats, and navigation for all the new surfaces

### Changed

- Category README pages now list their skills from generated tables (unchanged mechanic, all categories populated)

## [0.1.0] — 2026-11-26

### Added

- Initial release: 5 starter skills (Explain an Error, README Writer, Document Summarizer, AI Video Prompt Builder, Video Script Writer)
- Six-category structure, skill template, validators, and the auto-built skill tables
- Roadmap, Gotchas, CONTRIBUTING, Code of Conduct, issue templates, and link/validate CI

---

Tagging a release: `git tag v0.2.0 && git push origin v0.2.0` — release-drafter turns labeled PRs into the notes.
