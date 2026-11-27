# 🛠️ Merge to Release

**Chain: Changelog Generator → Release Notes Writer → Commit Message Writer.** Turn a milestone of merged work into a clean entry, a user-facing announcement, and a merge commit that ties the bow.

| | |
|:-|-:|
| **Skills** | [Changelog Generator](../skills/developer-extras/changelog-generator/README.md) → [Release Notes Writer](../skills/developer-extras/release-notes-writer/README.md) → [Commit Message Writer](../skills/coding/commit-message-writer/README.md) |
| **Best at** | Shipping a version with notes you would actually want to read as a user |
| **Time** | ~10 minutes |

---

## What it is for

The features are merged, the tag is about to be cut, and the commit log is a wall of squash titles. The first skill turns the log into a structured changelog entry, the second turns that entry into the announcement users read, and the third writes the merge/release commit that references both — with breaking changes honored at the top, where upgraders deserve them.

## Steps

1. **Load the Changelog Generator skill.**

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/changelog-generator/SKILL.md
   ```

2. **Paste the commit list and the version.** Keep its dropped-commits list — that is your audit trail for the release review.

3. **Load the Release Notes Writer skill** in the same chat:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/release-notes-writer/SKILL.md
   ```

4. **Hand it the changelog entry** and where the notes go (GitHub release, store, email). Check the short version stands alone — that is the test.

5. **Load the Commit Message Writer skill**:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/commit-message-writer/SKILL.md
   ```

6. **Describe the release diff** (the entry is the diff's story). It writes the conventional merge message: `chore(release): v1.4.0` with the entry in the body.

## Sample run

**Input (step 2):** v1.4 — feat: dark mode; fix: login loop; chore: deps; refactor: cache layer.

**Changelog (step 2 output, abridged):**

> ### Added — dark mode toggle. ### Fixed — login redirect loop. (Dropped: deps bump, cache refactor — no user-visible change.)

**Release notes (step 4 output, abridged):**

> Headline: Dark mode is here. Short version: dark mode for late nights; the login loop that ate some sessions is fixed. Breaking: export path changed to /exports.

**Commit (step 6 output):**

> chore(release): v1.4.0
> User-facing changes: dark mode (Added), login loop (Fixed), export path (Changed — see release notes).

## Tips

- The changelog is for the file; the release notes are for humans; the commit is for history. Keep the three tones.
- Breaking changes go at the top of every layer, not just one.

---

[⬅️ All workflows](README.md) · [🏠 SkillShelf Labs](../README.md)
