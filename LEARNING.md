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
- 2026-11-17 — A field that crosses layers (web `saveTabs` → daemon `PUT
  /api/projects/:id/tabs` → `setTabs` → `normalizeProjectTabsState` → DB)
  is only as persisted as the weakest forwarding seam. On PR #9490 the web and
  db layers were green, yet the route handler destructured `tabs`, `active`,
  `browserTabs` and silently dropped `designFilesTabHidden`; reload persistence
  was broken. Unit tests on inner layers cannot see a dropped field at the
  HTTP seam — every new API-boundary field needs a route-level PUT/GET
  round-trip test.
- 2026-11-17 — Upstream-idiomatic process identity on Paradev is launch-id based
  (`SUPERSET_AGENT_LAUNCH_ID="<pid>-<epoch>"`, wrappers export it before exec).
  PR #9850 (fixing #9683) reads it via the existing procfs/`ps -E` env readers
  and cross-checks PID reuse with /proc btime+starttime (Darwin: `ps lstart`),
  −30 s/+5 s tolerance, NaN → pid-only match. Process-name matching is the
  fallback, not the primary. An announced claimant on the issue ("I'd like to
  take this one") is who maintainers expect the PR from.
- 2026-11-17 — A size cap taken from a declared size is wrong for directory
  bundles: the wire `size` for a trace folder is the folder's own stat entry
  (a few hundred bytes on macOS), not the archive body. PR #2001 (argent) capped
  downloads at it and silently dropped iOS traces for cross-machine `argent
  link` users. Fix shape (proposed in-flight): archives always take the hard
  ceiling, single files cap at the declared size. Local fast paths (same-machine
  reads) mask this class of bug — only the cross-machine path exercises it.
- 2026-11-17 — Looper (`nettee` on open-design, `runner=reviewer · agent=codex`
  per the review footer) is an LLM-driven repo reader, not a test runner or a
  diff-skimmer: it re-reads the whole PR plus the surrounding source on every
  push ("Re-reads the PR on every new commit") and posts inline threads until
  none are actionable. It caught the #9490 persistence gap by tracing the
  web→daemon→normalizer path the PR never showed. It verifies by inspection
  when dependencies are absent ("The focused test run could not execute in
  this prepared worktree… coherent on inspection") and approves accordingly —
  CI plus local green is still the executable proof. Review output is
  machine-checkable: outcome=blocking/clean lives in an HTML comment, and the
  review auto-re-fires on push. Implication: make the full data path visible
  in the PR (route/handler/normalizer, not just the diff's happy path) and
  never claim an end-to-end property the diff doesn't visibly wire.
