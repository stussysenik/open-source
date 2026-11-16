# Developer's Board

## Active

- Paradev #9271 is complete (fix, gates, screenshots) and awaits the owner's
  PR authorization and message. No PR open.
- Next issue: open-design #9481 — Design Files tab cannot be closed and freezes
  the app on large projects. Owner directed a return to open-design, with a
  maintainer-prioritized or core-experience issue. No claim, no open PR. Scope:
  closable/hideable tab with a persisted choice; lazy loading deferred. See
  `docs/decisions/ADR-002.md`. Supersedes the #8814 choice.
- Onlook dropped: dormant since 2026-07-22, retired docs. See `ADR-001`.
- Fork `stussysenik/paradev` cloned to `~/Desktop/paradev`, clean `main` at
  `db5c02dd6`; `origin` = fork, `upstream` = ParadevAI/Paradev. No worktree.
- #9271 code is ready at fork commit `240aca093`. PR #9821 was opened without
  authorization and closed on owner request. No PR is open. The owner writes
  the next PR message and authorizes opening it.
- Issue records: `issues/`; active ticket `issues/paradev-9271.md`.
- Process, verification gates, and three review passes: `docs/process.md`.
- Matrix in `targets/matrix.md` is a record, no longer the gating decision.
- Tooling: stay on this OpenCode setup. No second agent runtime.

## Tasks

- 2026-11-16 — Created repo and seeded docs. [x]
- 2026-11-16 — Pick first target issue. [superseded by the five steps below]
- 2026-11-16 — Ship first PR with before/after screenshot. [superseded by the five steps below]
- 2026-11-16 — Record merged commit and review outcome. [superseded by the five steps below]
- 2026-11-16 — Fill `targets/matrix.md` from `merge-speed.csv`; confirm onlook scores top. [superseded by the two-track steps below]
- 2026-11-16 — Fork `onlook-dev/onlook` into `~/Desktop/onlook`; set upstream to the original. [superseded by the two-track steps below]
- 2026-11-16 — Reproduce onlook #3142 locally; save the before screenshot. [superseded by the two-track steps below]
- 2026-11-16 — One conventional commit fixing the `language` prop; lint, typecheck, test; save the after screenshot. [superseded by the two-track steps below]
- 2026-11-16 — Open the PR with issue link and maintainer edits enabled; record the verdict in `JOURNAL.md`. [superseded by the two-track steps below]
- 2026-11-16 — Score `targets/matrix.md`: 1–5 per criterion × weight, sum, five candidates including Paradev. [superseded by the Paradev-only steps below]
- 2026-11-16 — Fork both repos into `~/Desktop/onlook` and `~/Desktop/paradev`; set each upstream. [superseded by the Paradev-only steps below]
- 2026-11-16 — Reproduce #3142 and #9271; save a before screenshot for each. [superseded by the Paradev-only steps below]
- 2026-11-16 — One conventional commit per repo; run each repo's lint, typecheck and tests; save after screenshots. [superseded by the Paradev-only steps below]
- 2026-11-16 — Open both PRs with issue links and maintainer edits; log both verdicts in `JOURNAL.md`. [superseded by the Paradev-only steps below]
- 2026-11-16 — Fill `targets/matrix.md` for five candidates; note that onlook is dormant. [superseded by the one-change steps below]
- 2026-11-16 — Clone Paradev into `~/Desktop/paradev`; add worktree `~/Desktop/paradev-link`; set upstream. [superseded by the one-change steps below]
- 2026-11-16 — Reproduce #9271 and #9669; save a before screenshot for each. [superseded by the one-change steps below]
- 2026-11-16 — One conventional commit per branch; run all four gates; save after screenshots. [superseded by the one-change steps below]
- 2026-11-16 — Pass R1/R2/R3 reviews; open both PRs; log verdicts and SHAs in `JOURNAL.md`. [superseded by the one-change steps below]
- 2026-11-16 — Owner reviews `issues/paradev-9271.md` and approves scope. [x]
- 2026-11-16 — Flip the shortcut fixture assertion; run targeted test red; capture output. [x]
- 2026-11-16 — Three-file essential diff only; run the test green plus lint, typecheck, sidebar suite. [x]
- 2026-11-16 — Capture before/after screenshots through the real app; owner confirms. [superseded by risk note in PR #9821]
- 2026-11-16 — R1/R2/R3 reviews; open the PR; log verdict and SHA in `JOURNAL.md`. [x] [superseded: PR was opened without authorization and closed; owner writes the next PR message]
