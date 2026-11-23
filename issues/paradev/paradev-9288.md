# Paradev #9288 — late identification replies land in tmux as typed input

- Issue: https://github.com/ParadevAI/Paradev/issues/9288
- State: open, unclaimed, no open PR references it (re-verified 2026-11-17 against all 739 open PRs).
- Signal: full reproduction with byte-level trace and a bot triage that names
  the exact fix pattern. Severe: every TUI under `tmux attach` gets junk in its
  input line.

## Target selection

Rejected candidates and why: #9724 is claimed by another contributor in the
issue; #9402 spans risky rename-migration state; #8927 needs an unconfirmed
OpenCode 2.x SQLite schema; #8564's real fix is a SQLite cache; #9669's
reported ellipsis case cannot be fixed in the renderer, and its wrap case is
explicitly guesswork; #8248 and #9136 are unreproducible; #9753, #9178, #6822,
#9608, #9417 and #4987 already have PRs; #8814 is intentional behaviour.

## Root cause

tmux 3.8 sends DA2 (`ESC[>c`) and XTVERSION (`ESC[>q`) on attach and stops
recognising the replies after five seconds. The desktop answered them only
when a renderer parsed the bytes: a CLI-created terminal whose tab is closed
answered ~118 s late, and a reattaching pane answered an old query a second
time. tmux then treated the replies as typed keys, leaving
`0;276;0c>|Superset (xterm.js)` in the pane input.

The pty-daemon already answers OSC colour queries at the source, writes the
reply straight to the PTY and strips the query from delivered and replayed
bytes. Identification queries had no equivalent.

## Change

- Commit `3896a3a51` `fix(pty-daemon): answer identity queries early` on local
  branch `fix/daemon-identity-replies`, off pristine `db5c02dd6`. No push, no PR.
- New `TerminalIdentityQueries` streaming parser in the daemon, modelled on
  `TerminalColors`: answers DA1, DA2, XTVERSION and DECRQM 2026 with the exact
  bytes xterm.js produces, and strips the queries from the output stream. This
  makes the answer immediate and prevents a late renderer from answering twice.
- Wired into `Server` (onData, exit flush and handoff adoption), the session
  store, and the handoff snapshot (optional field, so older snapshots still
  load). A legacy replay buffer is sanitized without emitting a reply.
- `TERMINAL_VERSION_NAME` moved to `@superset/shared/constants` so the daemon
  and renderer cannot drift on the XTVERSION string.
- 9 files, 512 insertions, 11 deletions. 345 of the insertions are tests.

## Verification

- Red/green proven three ways: parser test failed with the module missing and
  3 cases failed on the first implementation; wiring test was `2 FAIL` before
  wiring and `3 PASS` after; the legacy-snapshot test was `1 FAIL` with the
  handoff fix temporarily reverted and passed after restoration.
- New tests 13/13 (10 parser + 3 wiring); neighbouring colour, snapshot and
  version-reply suites 31/31.
- Reply bytes matched against headless xterm.js first: DA1 `ESC[?1;2c`, DA2
  `ESC[>0;276;0c`, XTVERSION `ESC P >|<name> ESC \`, DECRQM `ESC[?2026;2$y`.
- `bun run lint` exit 0; `bun run typecheck` 42/42.
- Full daemon suite: 201 pass / 3 pre-existing `PTY tree kill` timeouts. Clean
  base has the same three failures (189 pass). No regression.

## Relationship to #6698

Complementary, not duplicate. `fix/replay-query-sanitize` NUL-pads replayed
queries in the host-service catch-up ring, covering CPR, kitty, DECRQSS and
OSC forms. This branch removes the four identity queries at the daemon source
so they are answered early; once merged, those four never reach the host ring.
The two branches touch different files and are independently testable.

## Limitations named for the PR

- No live tmux 3.8 desktop repro; evidence is the byte-level trace in the
  issue plus daemon-level wiring tests with a fake PTY.
- Only the four identification queries are handled. CPR and other queries
  still rely on the renderer, with the host-side replay sanitizer as cover.
- The hardcoded DA/DECRQM reply bytes match xterm.js 6.0.0; a future xterm.js
  that changes them would need this parser updated too.

## PR body — as published in PR #9888 (2026-11-17)

(The live PR body also carries cubic and CodeRabbit auto-summaries appended
below ours; not reproduced here.)

```
## What & why

tmux 3.8 asks the outer terminal for its identity on attach and stops
recognising the answers after five seconds. The desktop terminal answered in
the renderer, so a CLI-created terminal whose tab was still closed replied
minutes late. tmux then read the reply as typed input, leaving
`0;276;0c>|Superset (xterm.js)` in the pane of every TUI under tmux (#9288).

The pty-daemon already answers colour queries at the PTY source. Identification
queries now use the same path: answer DA1, DA2, XTVERSION and DECRQM 2026
straight to the PTY, and strip them from delivered and replayed bytes so a
renderer that attaches later cannot answer twice. Handoff snapshots carry the
parser state; older snapshots are sanitized without a reply.

## How I tested it

- Byte-for-byte replies verified against headless xterm.js.
- 13 new tests: every chunk split, byte-by-byte input, chunk carry across
  handoff, aborted/overlong sequences, legacy replay buffers, and a daemon-level
  test with two observers and a reattach.
- `bun run lint` and `bun run typecheck` pass. Neighbouring colour, snapshot and
  version-reply suites pass. Cherry-picked onto current `main` (`0f39bae78`):
  lint 0, typecheck 42/42, daemon suite adds 13 passing tests; the 3
  `PTY tree kill` timeouts are pre-existing on clean `main`.

## Checklist

- [x] PR title follows conventional commits (`type(scope): subject`)
- [x] `bun run lint` and `bun run typecheck` pass (CI fails on lint warnings too)
- [x] "Allow edits from maintainers" is checked on fork PRs
- [x] I have signed the CLA
```

## Activity

- 2026-11-17 — Re-verified against all 739 open PRs (title/body map):
  still no open PR references #9288. Complementary to #6698; both ready.

## Lifecycle checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 4 — Publish complete 2026-11-17: PR #9888 (`3896a3a51`).

## Published

- 2026-11-17 — Verified against current upstream `main` (`0f39bae78`, post-#9875):

  branch cherry-picks clean; `bun run lint` 0; `bun run typecheck` 42/42;
  `bun test packages/pty-daemon` — 202 pass / 3 `PTY tree kill` timeouts; the
  same three timeouts and 8 unhandled `ENOENT`/`trustd` errors appear on a
  clean `main` run (189 pass). No regression; the 13 new tests are the delta.
  Fork branch already carried the commit (`3896a3a51`); no upstream PR
  cross-references the issue. Approved by owner; published as PR #9888,
  maintainer edits on, CLA pass. Step 4 complete.

## Live status 2026-11-18

- 2026-11-18 — `gh pr view 9888`: OPEN, not draft, head
  `3896a3a51d4516a26762aa6bd650cd283dbf3d18`, `BLOCKED`, `REVIEW_REQUIRED`;
  no human review, only CodeRabbit comments at 2026-11-17T14:59Z.
  Maintainer edits on, CLA pass. Awaiting human maintainer review.
- 2026-11-22 — Superseded by maintainer PR #10133 (merged 2026-11-22, commit
  `9dbcff8`): diagnosis credited by name, this PR's code not used. PR #9888
  still OPEN/unmerged with no supersession note. Full analysis and fork:
  [paradev-10133.md](paradev-10133.md).
