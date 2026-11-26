# 🐞 Fix and Verify

**Chain: Explain an Error → Test Writer.** Fix the bug once, then make sure it stays fixed.

| | |
|:-|-:|
| **Skills** | [Explain an Error](../skills/coding/explain-error/README.md) → [Test Writer](../skills/coding/test-writer/README.md) |
| **Best at** | Any error that just cost you an hour and you do not want to meet again |
| **Time** | ~5 minutes plus the fix |

---

## What it is for

The bug is fixed. Two weeks later, the same bug is back, because nothing pinned it down. This workflow closes that loop: the first skill gets you a real diagnosis (what happened, why, the fix, how to check), and the second turns that check into a regression test — the automated proof that the bug cannot quietly return.

## Steps

1. **Load the Explain an Error skill.**

   Paste its raw link or attach its `SKILL.md`:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/explain-error/SKILL.md
   ```

2. **Paste the error and the code around it.** Apply the fix from its "How to fix it" steps. Keep its "How to check it worked" line — that is the spec for the regression test.

3. **Load the Test Writer skill** in the same chat:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/test-writer/SKILL.md
   ```

4. **Paste the fixed code plus the original error** ("write a test that would have failed before this fix and passes now"). That framing — fails before, passes now — is the definition of a regression test.

5. **Run the tests.** If you can, revert your fix for a moment and watch the new test go red; then restore the fix and watch it go green. A test you have seen fail is a test you can trust.

6. **Commit both together** — fix and test in one commit, with a message like `fix(parser): reject empty input (regression test included)`. A fix without its test is a fix on loan.

## Sample run

**Input (step 2):**

```text
NameError: name 'user_name' is not defined
```

**Diagnosis (step 2 output, abridged):** the variable is used before it exists; fix is to define it before `print(user_name)`; check is "run `python app.py`, expect the greeting, no traceback".

**Test (step 4 output, abridged):**

> `test_greeting_uses_defined_user_name` — builds the app state the way the fix does, and asserts the greeting renders without raising.

## Tips

- The error's "how to check it worked" line is usually the test's name and body waiting to be written.
- If the bug lives in one narrow function, prefer one narrow test over a broad integration suite.
- Meeting the same class of bug twice a month? Add the pattern to your [Gotchas](../gotchas/README.md) page — and a test per pattern.

---

[⬅️ All workflows](README.md) · [🏠 SkillShelf Labs](../README.md)
