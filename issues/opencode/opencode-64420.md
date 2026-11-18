# opencode #64420 — removing theme from cli.json does not revert to default

Status: FIX COMPLETE and PUSHED 2026-11-18. Commit `e97f6a1557`
`fix(tui): restore default theme` on `~/Desktop/opencode` branch
`theme-config-reset`, rebased onto `origin/dev` `ae88eb6a7a` and pushed to
`stussysenik/opencode:theme-config-reset` (remote read back matches local).
PR creation BLOCKED at the account level: `CreatePullRequest` GraphQL permission
error and REST `POST /repos/anomalyco/opencode/pulls` HTTP 404, while other
forks created PRs into `dev` at the same time. PR body prepared at
`/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/pr-body.md`.
Issue: https://github.com/anomalyco/opencode/issues/64420
No claim comment posted; no PR open for this issue as of the last live recheck.

## Why this issue

`reproduced`, `type/bug`, `area/tui`, `version/v2`, `platform/windows`.
Reporter `mezen`, opened 2026-11-17. Platform label is Windows, but the root
cause is in shared TUI context code and reproduces on macOS in a test.
Maintainer bot (`opencodejr[bot]`) reproduced on 2.3.0 and dev `a9a35b4` with
an `opencode-drive` script, screenshots and recording attached to the issue.
Re-checked 2026-11-18: issue OPEN, no cross-referenced PR, no PR search hit.

## Root cause — established in base code, not inferred

`packages/tui/src/context/theme.tsx` initialises `draft.active` to
`config.theme?.name ?? "opencode"` (line 139), but the reactive effect that
follows (lines 144–149) was:

```
const theme = config.theme?.name
if (!theme) return
setStore("active", theme)
```

When the `theme` key (or its `name`) is removed from `cli.json`, the watcher
re-applies the config, the effect re-runs, `theme` is `undefined`, and the
early return leaves `active` on the last explicitly applied theme. Init has a
default; the reactive path does not — that asymmetry is the bug. Manual
`set()` writes through to config (via `configState.update`), so the early
return guards no transient state and can be removed safely. `/reload` does not
help because it re-applies the same theme-less config.

## Fix

One line in `packages/tui/src/context/theme.tsx`:

```
const theme = config.theme?.name ?? "opencode"
// `if (!theme) return` removed
```

Same shape as the competitor's unpublished patch, but derived independently
from base code before comparing (their diff was used only as a file pointer).

## RED → GREEN evidence

Regression test in `packages/tui/test/cli/tui/theme-mode.test.tsx`, two cases
via `test.each(["theme", "name"])`: drive the real `ConfigProvider` →
`ThemeProvider` → rendered-text chain, switch to `tokyonight`, then delete
either `theme` or `theme.name` and assert the default is restored. Asserts the
resolved theme name, the resolved color, the actual rendered framebuffer
(`app.captureCharFrame()` contains `opencode <defaultColor>`), plus preserved
mode and lock.

- RED on base: both cases fail with `Expected: "opencode" / Received: "tokyonight"`; existing 5 tests pass.
- GREEN after fix: 7 pass / 0 fail, 46 expect() calls.
- Re-verified: reverted the fix → RED again (2 fail); restored → GREEN again.
- Adjacent theme/config suites (7 files): 86 pass / 0 fail, 3425 expect() calls.

## Gates (exact tree, repo-pinned toolchain)

- `bun run check` — 35/35 tasks PASS (bun 1.4.4 pinned by `packageManager`;
  local bun 1.3.12 lacks built-in `bun check`, so used the cached 1.4.4 binary
  with `/opt/homebrew/bin` (node v26.5.1) on PATH to clear a broken pnpm node shim).
- `bun run typecheck:tsc` — 33/33 PASS.
- Full TUI suite hits an unrelated OpenTUI runtime-plugin import stack overflow
  (SIGKILL); targeted suites plus `bun run check` are the gate for this change.
- `bun.lock` clean; `git status --short` shows only the two intended files.

## Competitor / claim state

Fork `1052326311` has unpublished branch `theme-config-reset` at
`0488d1cb157b5aae85047390d9b7b6d349a1d293`, based on older dev `a9a35b4`;
PR creation was blocked by a CreatePullRequest permission error. Our branch was
cut from dev `a40c6d7f68`, then rebased onto `ae88eb6a7a` before push. Recheck
live for a new PR before opening.

## Push and PR state — 2026-11-18

Owner approved publication: "Yes let's get it push it". Local identity set to
`stussysenik <35629779+stussysenik@users.noreply.github.com>`; commit
`426a529ecf` rebased onto `origin/dev` `ae88eb6a7a` as `e97f6a1557`. Pre-push
hook requires repo-pinned bun 1.4.4 (local 1.3.12 fails); with it on PATH the
full pre-push gate printed `35 successful, 35 total` and the push to
`stussysenik/opencode:theme-config-reset` succeeded. `git ls-remote fork`
returned `e97f6a1557`, matching local.

Real before/after visual proof captured from `app.captureCharFrame()` at 40x2
and embedded in the PR body: base, after removing the theme key, renders
`tokyonight rgba(0.22, 0.38, 0.75, 1.00)`; fixed renders
`opencode rgba(0.10, 0.10, 0.10, 1.00)`. Capture script deleted; tree clean.

PR creation failed on every automated route:
- `gh pr create --repo anomalyco/opencode --base dev --head stussysenik:theme-config-reset`
  → `GraphQL: stussysenik does not have the correct permissions to execute
  CreatePullRequest`.
- REST `POST /repos/anomalyco/opencode/pulls` (via `gh api`, via JSON input, and
  raw curl) → HTTP 404 `Not Found`. Same 404 on a second probe branch.
- `gh pr create --web` opened no PR.

Diagnosis (corrected 2026-11-18): per-repo concurrent-open-PR cap of 3 for
users without write access. We hold exactly 3 open PRs in `anomalyco/opencode`
(#64650, #64672, #64701); #64701 opened 16:37 UTC, the 4th failed ~17:54 UTC.
Not a rate limit (core 4868/5000, GraphQL 4996/5000, no 429/Retry-After), not
issues (10 open globally), not global PRs (40 open globally, cap is per-repo).
`viewerPermission: READ` on the repo; no `x-github-sso` header. GitHub's
"Limiting concurrent open pull requests for users without write access" setting
returns exactly this GraphQL permission error + REST 404 — confirmed in
`NousResearch/hermes-agent#144309`, where the web page named the cap and PR
creation resumed after two PRs were closed. Forks with write access (Windows81,
dancvv, ...) are unaffected. A fork-PR probe (#1) and branch `zz-pr-probe`
were cleaned up. Do NOT switch to the `mxzou` identity.

Next (owner decision 2026-11-18): wait. No bypass request, no live PR closed.
A draft probe failed with the same `CreatePullRequest` error and created no PR,
so drafts count toward the cap and every automated route is exhausted. Hold new
opencode fronts until #64650/#64672/#64701 resolves, since any new fix would be
blocked at PR creation too. Trigger: when a slot frees, recheck the live claim
(issue open, no cross-ref, no fork PR), create the PR with the prepared body,
handle any bot review. Do not report shipped until a PR exists and the live
claim recheck is clean.
