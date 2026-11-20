# TypeGPU #2821 — unary float functions reject `number | vec` unions

Status: NO PR. Owner directed "we'll close this one elsewhere" on 2026-11-20.
Work stopped at the diagnosis stage; the failing test exists locally but RED
was never confirmed because dependency install had not finished. No fork, push,
PR, issue comment or review reply from this session.

Issue: https://github.com/software-mansion/TypeGPU/issues/2821
Repo: `software-mansion/TypeGPU`. Upstream `main` at `1c372942`.
Clone: `~/Desktop/TypeGPU` (418M). Local branch `fix/2821-std-union-signatures`
off that main, local git identity `stussysenik` /
`35629779+stussysenik@users.noreply.github.com`.

## Root cause

The public overloads of the unary float functions in
`packages/typegpu/src/std/numeric.ts` constrain `T` to vector instances. The
implementation signature widens `T` to `| number`, but implementation signatures
are invisible to callers. A value typed `number | d.v2f` therefore matches
neither overload and TypeScript rejects the call.

`abs` is the control that proves it: its overload is written with
`NumVec | number`, so the same union is accepted. The fix is to widen the
public overloads the same way, not to special-case `sign` or `floor`.

## Maintainer guidance (from the issue thread)

aleksanderkatan and iwoplaza both said the fix should be general across all
unary float functions, not just the two named in the report. Do not ship a
single-function patch — it will be rejected on that basis. That is the reason
the local test file covers all 26 functions, not just `sign` and `floor`.

## Local state at handoff

- `packages/typegpu/tests/std/numeric/sign.test.ts` — newly added, uncommitted.
  Contains the issue repro plus one case for each of the 26 functions the
  maintainers named. Uses `import * as std from 'typegpu/std'` and `type v2f`
  from `typegpu/data`; all 26 confirmed exported from `std/index.ts`.
- `packages/typegpu/src/std/numeric.ts` — untouched. The 26 overloads still
  need `| number` added to match the implementation signatures.
- `node_modules` ~497M installed, bin links not yet created. RED was never
  observed; do not claim a failing repro without finishing install and running
  the targeted test.

## If this is reopened

1. Finish `pnpm install` and confirm bins linked.
2. Run the new test file on pristine `main` — expect RED before any source edit.
3. Widen the 26 public overloads in `numeric.ts` to include `| number`, matching
   the existing implementation signatures and the `abs` overload.
4. Re-run the targeted test GREEN, then the repo gates (`test:types`, style,
   circular deps) per `docs/typegpu-pr-conventions.md`.
5. RED→GREEN, one regression test per fix, two DCO-signed commits as
   `stussysenik`. Publishing and PR body remain owner-gated; zero review replies.

## Why no PR this session

Owner redirected: "we'll close this one elsewhere continue working on penpot /
software-mansion issues". Scope is handed off as a diagnosis-only record.

## Activity

- 2026-11-20 — Opened this handoff record. Root cause and maintainer guidance
  captured from the issue thread; branch, uncommitted test file and incomplete
  install recorded. No remote state changed, no PR, no review reply. Owner
  decided the issue is closed elsewhere; no fix shipped from this session.
