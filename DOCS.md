# Developer's Board

## Active

- LIVE: Paradev PR #9821 reopened 2026-11-16 on the owner's `let's reopen it`.
  State only; body untouched. Fix is `240aca093` on local `fix/sidebar-pinned`;
  PR head is fork `main`. Gates re-verified: targeted 12 pass, lint 0,
  typecheck 42/42, sidebar 218/218. Before/after images attached.
- Owner's next three acts, in order: (1) swap "One concern, three files" for
  the upstream CLA item, unticked, (2) "Fix for #9271" → "Fixes #9271",
  (3) post the CLA comment `I have read the CLA Document and I hereby sign the
  CLA`. "Allow edits from maintainers" verified `true` on reopen. CLA
  Assistant is the only gating check; CodeRabbit and cubic are advisory.
- Resume options: (1) finish the three acts, watch CLA go green — recommended;
  (2) respond to review feedback on fork `main` after a fresh explicit yes;
  (3) close again. If closed, log the reason; no reopen without new evidence.
- Follow-up commits must land on fork `main`, not `fix/sidebar-pinned`.
  `docs/paradev-conventions.md` holds the full follow-up loop.
- ULTIMATE.md priority stack applied and committed locally at `73e6de3`
  (`docs(rules): add priority stack`); tree clean, no push.
- PR #9821: CLA Assistant PASS, owner's CLA comment posted, zero review
  comments. CodeRabbit `fail` is stale ("The pull request is closed") from
  before reopen. Waiting on human maintainer review.
- Two owner-only body edits still pending: "Fix for #9271" → "Fixes #9271";
  "One concern, three files" → upstream CLA item, unticked.
- Time-box: park #9821. Check point 2026-11-23 (five business days). If no
  human activity by then, the owner posts one short ping. No polling before.
- Forecast from history: most likely a silent wait then maintainer squash-merge
  (#9815, #9822 merged recently); possible one small change request; possible
  no human review at all. No SLA. Do not babysit it.
- Open Design #9481 is untouched and unpublished.
- Open Design #9481 fix is committed as `fdc80b8` on
  `fix/design-files-tab-close` in `~/Desktop/open-design`. Red tests, full
  suites, both typechecks, production build and real-app screenshots all pass.
  No fork, push or PR. See `issues/open-design-9481.md` and `ADR-002`.
- No fork or PR for open-design yet: publishing stays an owner gate. The owner
  writes the PR message.
- Re-verified 2026-11-16 on `fix/sidebar-pinned`: targeted shortcut test 1 pass,
  lint exit 0, typecheck 42/42, desktop build 2/2 (arm64 DMG and zip).
- Onlook dropped: dormant since 2026-07-22, retired docs. See `ADR-001`.
- One clone per repo, one branch per change: `docs/structure.md` lists the map.
  No worktree is open.
- Issue records: `issues/` — `paradev-9271.md`, `open-design-9481.md`.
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
- 2026-11-16 — Commit campaign work and record the open-design choice. [x]
- 2026-11-16 — Clone open-design upstream; write red tests for close/persist. [x]
- 2026-11-16 — Apply the smallest fix; run affected suites, typechecks and build. [x]
- 2026-11-16 — Verify close, reopen and reload persistence in the real app. [x]
- 2026-11-16 — Document the clone/branch map so Paradev and open-design stay separate. [x]
- 2026-11-16 — Fork open-design and open the PR. [blocked: owner authorization and PR message]
