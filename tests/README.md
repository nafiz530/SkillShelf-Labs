<div align="center">

# 🧪 Tests

**Automated checks that keep every skill honest.**

</div>

---

## What runs in CI

| Command | What it checks |
|---------|----------------|
| `python scripts/validate_skills.py` | Front matter, raw links, level badge, example section |
| `python scripts/build_index.py --check` | Tables, `catalog.json`, and gallery counts are current |
| `python scripts/skill_tests.py check` | Each skill says when to use it, has 3+ rules, a worked example, no secrets, no personal details, and no "real run" claim |
| `python scripts/skill_tests.py cases --check` | `eval-cases.json` matches the skills |
| `python scripts/deep_audit.py --check` | Deep audit: trigger phrasing, all standard sections, real examples, near-duplicate descriptions |

## Eval cases

[`eval-cases.json`](eval-cases.json) is generated from the skills: for each one, the README example input and the headings the skill's **Output format** promises. Regenerate it with `python scripts/skill_tests.py cases`.

## Live eval (optional, needs an API key)

```bash
export ANTHROPIC_API_KEY=...        # your key; never commit it
export SKILLSHELF_MODEL=<model id>
python scripts/skill_tests.py eval              # every skill
python scripts/skill_tests.py eval code-reviewer # one skill
```

It sends each `SKILL.md` as the system prompt and the example input as the user message, then checks that the reply contains every promised heading. This is a smoke test for format, not a grade for quality, so read a few replies yourself before trusting a skill.

## Manual verification

[`manual-verification.md`](manual-verification.md) records a manual pass over the eval-case inputs of flagship skills: each input was run through the skill's `SKILL.md` instructions and the reply was checked against every promised heading. It is a sample, not a sweep — CI covers all 600 skills on every push.
