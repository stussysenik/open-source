# LEARNING.md — the learning log

Append-only. One dated line per learning: `YYYY-MM-DD — <what you now know>`.
A changed mind is a new line marking the old one superseded, never an edit.

- 2026-11-16 — Storybook merges PRs with merge commits, not squash: six recently
  merged PRs (#37391, #37411, #37393, #37427, #37454, #37314) all have a
  `Merge pull request #n ...` merge commit and carry 4–30 commits. A review-driven
  follow-up commit is normal; keep the PR open and do not force-push to reach one
  commit. Cleanliness means one concern per PR, not one commit per PR.
- 2026-11-16 — Greptile scores are commit-bound, not body-bound. On #37488 the
  only review was 3/5 on `36200fa`, and its inline P1s stayed visible after a
  code fix pushed as `a4102a2` because the new review had not posted yet. Fix the
  diff, push, then retrigger; a body rewrite cannot raise the score.
