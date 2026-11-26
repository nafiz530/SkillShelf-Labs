# 🛡️ Review Before Merge

**Chain: Code Reviewer → Test Writer → Commit Message Writer.** Ship one change with confidence, in order.

| | |
|:-|-:|
| **Skills** | [Code Reviewer](../skills/coding/code-reviewer/README.md) → [Test Writer](../skills/coding/test-writer/README.md) → [Commit Message Writer](../skills/coding/commit-message-writer/README.md) |
| **Best at** | A small-to-medium change you want reviewed, tested, and committed cleanly |
| **Time** | ~10 minutes plus fixes |

---

## What it is for

You wrote the code and it works — the next three jobs are: find what you missed, lock in the behaviors you fixed, and write the commit message a reviewer would applaud. The three skills do exactly those jobs in order. For multi-file diffs with real stakes, swap the Code Reviewer for the [Code Review Pipeline](../skills/coding/code-review-pipeline/README.md) skill.

## Steps

1. **Load the Code Reviewer skill.**

   Paste its raw link or attach its `SKILL.md`:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-reviewer/SKILL.md
   ```

2. **Paste the code or diff plus one line on what it should do.** Fix the 🔴 findings; note the 🟡 ones the tests should pin down.

3. **Load the Test Writer skill** in the same chat:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/test-writer/SKILL.md
   ```

4. **Paste the fixed code** (plus the review's flagged edge cases: "cover the empty-list case the review flagged"). Run the tests it writes; a red test here means the fix or the test needs another look.

5. **Load the Commit Message Writer skill** in the same chat:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/commit-message-writer/SKILL.md
   ```

6. **Paste the final diff** (or the change list) plus your issue number if you have one. Commit with the message it gives you.

## Sample run

**Input (step 2):** a 20-line `average()` function.

**Review (step 2 output, abridged):** 🔴 division by zero on empty input — fixed; 🟡 name `average` is ambiguous in a stats module.

**Tests (step 4 output, abridged):**

> `test_average_of_normal_list`, `test_average_of_single_item`, `test_average_of_empty_list_raises` — all green under `pytest -q`.

**Commit (step 6 output):**

> ```text
> fix(stats): handle empty input in average
>
> Return None with a logged warning instead of crashing on
> an empty list, and pin the behavior with three tests.
> ```

## Tips

- Run the tests before writing the commit; the message should describe tested code.
- If the review says "needs rework", stop the workflow — do not write the commit yet.
- Squash mentality: if the diff now contains two ideas, split the commits; the skill will tell you.

---

[⬅️ All workflows](README.md) · [🏠 SkillShelf Labs](../README.md)
