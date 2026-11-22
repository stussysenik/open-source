# vuejs/core #16402 — Nested brackets truncate dynamic directive arguments

Status: in progress 2026-11-22.
Issue: https://github.com/vuejs/core/issues/16402
Repo: `vuejs/core`. Base: `main` at
`7de9e41b6` (`release: v3.5.46`). Clone `~/Desktop/vue-core`, branch
`fix/nested-brackets-dynamic-arg`, fork `stussysenik/core-1`. Identity
`stussysenik <35629779+stussysenik@users.noreply.github.com>`.
No issue comment or review reply posted.

## Issue

Reporter: with `prefixIdentifiers: true`, parsing
`<div :[items[index].prop]="value"/>` truncates the dynamic argument to
`items[index` and reports `X_INVALID_EXPRESSION` with
`Unexpected token, expected "]"`. Expected `items[index].prop` with no error.
Issue filed 2026-11-22T16:48Z, zero comments, no linked PR at check time.

## Root cause

`packages/compiler-core/src/tokenizer.ts` `stateInDynamicDirArg` (line 750)
switches back to `State.InDirArg` on the first `CharCodes.RightSquare`. It keeps
no bracket depth, so the `]` that closes `items[index` ends the argument before
`.prop` is read. The parser then validates the truncated expression and emits
the error. The outer-bracket slice in `ondirarg`
(`packages/compiler-core/src/parser.ts:248-263`) is otherwise correct.

## Change

- `packages/compiler-core/src/tokenizer.ts`: add a `dynamicDirArgBracketDepth`
  counter, reset it when entering `State.InDirDynamicArg`, increment on `[`,
  and only close the argument on `]` when the counter is zero.
- `packages/compiler-core/__tests__/transforms/vBind.spec.ts`: regression test
  `dynamic arg with nested brackets` from the issue, asserting no error and
  `arg.content === 'items[index].prop'`.

## Conventions / publishing

Mined 30 most recent merged community PRs on 2026-11-22: titles are
`fix(scope): lowercase description (fix #N)`, bodies open with `close #N`
followed by a short technical paragraph, merge method is squash, commits follow
`.github/commit-convention.md`, target `main` for bug fixes (new API surface
would target `minor`). No PR template at `.github/PULL_REQUEST_TEMPLATE.md`;
`.github/contributing.md` is the governing guide. Tick "allow edits from
maintainers" when opening.

## Evidence

- RED on pristine tokenizer: `pnpm exec vitest run packages/compiler-core/__tests__/transforms/vBind.spec.ts -t "dynamic arg with nested brackets"` exit 1 — `AssertionError: expected "vi.fn()" to not be called at all` and `SyntaxError: Error parsing JavaScript expression: Unexpected token, expected "]" (1:12)`.
- GREEN with fix: focused test 1/1 exit 0; `vBind.spec.ts` 20/20 exit 0; `pnpm exec vitest run --project 'unit*'` 4178 passed / 6 skipped (185 files) exit 0.
- Gates on the exact committed tree: `pnpm check` (tsc) exit 0, `pnpm lint` (eslint) exit 0, `pnpm exec prettier --check` on both changed files exit 0.
- Full suite: 197 passed | 1 skipped files, 4302 passed | 6 skipped tests, exit 0.
- Commit `b1ce11f6173b1dcbe8bf82d5643a7d6779af14e8`; GitHub API reports `author: stussysenik`, `committer: stussysenik`, `verified: true`.
- Branch `fix/nested-brackets-dynamic-arg` pushed to `stussysenik/core-1`; `git ls-remote origin refs/heads/fix/nested-brackets-dynamic-arg` returned `b1ce11f6173b1dcbe8bf82d5643a7d6779af14e8`.
- PR https://github.com/vuejs/core/pull/16405 read back OPEN, MERGEABLE, not draft, base `main`, head `b1ce11f6`, `maintainerCanModify: true`, `author: stussysenik`; title and body match the mined conventions.
- Pre-push hook initially blocked on 36 e2e failures. Control run of the same e2e spec on pristine `upstream/main` (`7de9e41b6`) failed identically (2 assertion failures + 2 puppeteer `remoteObject` errors), so it was baseline. Root cause of the hook failure: e2e HTML files load a built `vue.global.js`; `pnpm exec node scripts/build.js vue -f global -d` plus `pnpm exec playwright install chromium` supplied the two missing local prerequisites and the hook then passed — no `--no-verify` used.
- `gh pr checks 16405`: CodeRabbit pending, Vercel pass (canceled by ignored build step); no Actions runs listed on the fork branch, so no upstream CI claim.

## Activity

- 2026-11-22 — Issue verified OPEN with no comments and no open PR; repo mined; fork `stussysenik/core-1` created; RED repro test written.
- 2026-11-22 — Root-caused to the tokenizer closing dynamic args at the first `]`; added bracket-depth tracking, GREEN across focused spec, full unit suite, tsc, eslint, prettier; committed `b1ce11f6`.
- 2026-11-22 — Published on owner go: branch tip read back, PR #16405 opened on `main` and read back OPEN/MERGEABLE with maintainer edits on; no issue comment or review reply posted.
