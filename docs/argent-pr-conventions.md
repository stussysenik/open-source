# Argent fix-PR conventions

What `software-mansion/argent` expects for a small fix PR. Distilled from the
2026-11-17 merged-community-PR mine (raw report:
`docs/research/2026-11-17-argent-merged-prs-raw.md`; the #2001 autopsy:
`docs/research/2026-11-17-swe-learning-argent-2001.md`). Read before opening
or replying to any PR here.

Scope caveat: 530 merges in 150 d; the 30 most recent *community* merges were
inspected (2026-08-21→11-13). Org-side means MEMBER/COLLABORATOR/OWNER;
`patrickmichalik`, `blazejkustra` excluded (company = Software Mansion).

## Merge mechanics

- **Squash, 30/30** — subject = `<PR title> (#n)`, single parent.
- **Zero labels on all 30** — labels are not the gate here.
- No PR template, no CODEOWNERS, no CLA in CI (one sign phrase ever, #1602).
  Repo hygiene = reviewer eyeball + CI, not templates.
- Merge actors concentrate: `hubgan` 9, `filip131311` 6, `latekvo` 6,
  `kacperkapusciak`/`kasperski95` (self-click after approval, unverifiable
  rights — flagged), `pFornagiel` 1. 29 human approvals across 27 PRs;
  3 docs PRs merged with zero human review (#1211, #1050, #889).
- Fork CI: the 30 are all returning contributors — none showed
  `action_required`. **First-time forks sit at `action_required` until a
  maintainer approves once** (our #2001/#2002 state), then run normally.

## Turnaround

Median **44.4h** (mean ~135h). Fastest: docs <1h (#889 0.0h). Slowest: native
features — #843 48d (filip131311 live-tested on iOS/tvOS hardware), #783 19.6d
(hubgan's Pixel 7/iPhone 17 Pro measurements + full rewrite), #954 15d.
Approval → merge minutes in all approvals. No review SLA; slow PRs wait on the
author, not the reviewer.

## Review culture — measurement-first

- **Claims over claims: devices over code.** hubgan's #783 inline is the house
  example: "`text()` gives text, not the bytes of the response… Measurements
  on a Pixel 7 emulator (API 34, RN 0.81.5): 1024-byte `application/octet-stream`:
  main gives 1024 B, this branch gives 2048 B… `Fetch 500 MB`. The request
  transferred no data."
- **Regression hunts one platform over**: latekvo on #1439 found an RN ≤0.72 /
  Vega VVD regression from a debugger flag "not present in any released RN
  version… almost added to `0.76` but dropped".
- **Docs-accuracy nits block** when an agent could be misled (jwajgelt on
  #1172: "`bootstatus <UDID> -b` actually boots _and_ waits… let's not
  advertise that").
- **Cross-reference sweeps after deletions** (latekvo on #954).
- **Empty-body APPROVEDs dominate** for small correct fixes; reviews read as
  evidence dumps, not prose.
- **Reviewer silence ≠ rubber-stamp**; docs PRs merge with no human eyeball.
- **CHANGES_REQUESTED always closes via author rework + re-review** — 1439
  (2 rounds), 954 (2), 1172 (3), 783 (2). Never left standing at merge.

## Author style that merges

- Brief, SHA-anchored: "Fixed in `6b22ac8:` …". "Agreed." then rewrite (#783).
- Pushback is scoped and informational ("i think that is expected due to a
  redirection statement…" #968 — accepted twice).
- No apologies, no essays, no negotiation with a rejection.
- Zero code comments from author; engagement = commits (#1439).
- Maintainers fix forward on branches (filip131311 pushed 2 commits to #843's
  branch; latekvo amended #1602 install hint and merged).
- Keep "Allow edits from maintainers" on; new commits, never force-push after
  review starts (CONTRIBUTING: "Address feedback with new commits").

## CONTRIBUTING.md / CLAUDE.md essentials

- Node **22 (22.22.2+), 24 (24.15+), or 26+**; macOS + Xcode for iOS work;
  download prebuilt native binaries before `npm run build`
  (`download:simulator-server`, `download:native-binaries`, `download:trace-processor`).
- Tests per package (`npm test -w @argent/registry`).
- Knip gate is **`--max-issues 0` on an unbuilt tree** (`npx tsc --build --clean`
  first) — built-tree knip passes locally while CI fails.
- Tool/skill description or schema changes: run `npm run harness-check`
  (real agent CLIs vs your build) and `npm run render:agent-context` — the
  SpiderShield / Skill-description-quality checks enforce wording.
- Root `CLAUDE.md`: **docs ship in the same PR** (`packages/docs/` —
  `reference/` + `features/`; `npx docusaurus build` + `npm run format`);
  "If no docs update is needed, say so in the pull request description."
- Type-prefixed title (`fix:`, `feat:`, `chore:`, `docs:`, `refactor:`, `test:`)
  feeds the auto-generated changelog. `Fixes #n` customary for bug fixes, not
  enforced.

## Hard expectations per PR type

| PR type | Bar |
|---|---|
| Native/platform (iOS/Android/simulator) | Live device/simulator evidence with argv/byte counts/repro steps; otherwise likely bounce (#843, #783, #1664) |
| Tool/skill description edits | SpiderShield + Skill-description-quality checks green; render/harness-check before push |
| Docs | Cheap lane; accuracy nits still block; empty-eyeball merges happen |
| Bug fix | `Fixes #n` + regression test preferred (not enforced) |
| Any PR | One concern; docs in the same PR or a "no docs needed" line in the body; no force-push after review starts |

## Process notes for OUR fork

- First-time contributor: our fork PRs sit at `action_required` until a
  maintainer approves CI once — budget for it; it is expected, not a block.
- No human reviews our PRs → wait; do not self-close; answering reviewers'
  bots with fix SHAs is the norm.
- Diplomat (internal AI reviewer, pasted by latekvo labeled `[Diplomat, Opus 5]`)
  — "Feel free to ignore both the comments left by Diplomat" (latekvo, #954).
- iOS simulator work cannot run on this machine's Linux Docker; reproduce
  boundaries via the Docker/wire loop or honestly label "unverified".
- Our live PR #2001: hubgan review pending; fix local; push requires owner yes.
  HEAD = archive-handles ignore declared `size` (2 GiB ceiling).
