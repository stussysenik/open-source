# TypeGPU #3251 — PR packet (unpublished)

State: local commit only. 2026-11-16. Publishing needs the owner's explicit
yes and the owner writes the final PR message. Draft body:
`issues/typegpu-3251-pr-body.md`. Standard: `docs/typegpu-pr-conventions.md`.

Clone: `~/Desktop/typegpu`. Branch: `fix/array-type-mismatch` off clean `main`
`4faaec9`. Commit: `bbb70ba fix: throw on incompatible array types`.
Four files, +319/−119. No fork, remote change, push, PR or issue comment.

Title: `fix: Throw on incompatible array types`

## Verified on this exact tree

| Gate | Result |
|---|---|
| new tests on pristine main | 5 fail / 3 pass (exit 1) |
| new tests with fix | 9/9 pass (exit 0) |
| full typegpu unit suite | 211 files, 3150 passed |
| `pnpm --filter typegpu run test:types` | exit 0 |
| `pnpm test:style` | exit 0 |
| `pnpm test:circular-deps` | exit 0 |

Abstract-cast handling from #3307 is intact. The #2521 struct-array case is
covered by a test. Browser and built-package projects were not run.

## Owner publishing commands

```bash
cd ~/Desktop/typegpu
# fork to stussysenik/TypeGPU, add remote, then:
git push fork fix/array-type-mismatch
gh pr create --repo software-mansion/TypeGPU \
  --base main --head stussysenik:fix/array-type-mismatch \
  --title "fix: Throw on incompatible array types" \
  --body-file ../open-source/issues/typegpu-3251-pr-body.md
```

Enable "Allow edits from maintainers" at creation. Verify the first line is
`Fixes #3251` and the cross-reference appears on the issue.

## Follow-up loop

1. Request iwoplaza explicitly at opening — bots do not approve; #3323 died
   from eight days of bot-only review and a self-close. cieplypolar and reczkok
   are alternates.
2. Answer every Copilot and pullfrog finding in-thread with the fixing SHA.
3. Keep `build-and-test` green; `test:circular-deps` is inside it and killed
   both prior attempts.
4. Do not self-close. Wait for a human approval and merge.
5. No reviewer reply or issue comment without a fresh owner yes.

## Gaps

- No live WebGPU/runtime verification — resolution-time evidence only.
- #2521 stays open unless the owner decides to close it in the same PR; the
  draft body links it for triage and does not claim to close it.
- If a maintainer prefers a different diagnostic wording, change only
  `arrayConversionError` in `packages/typegpu/src/tgsl/conversion.ts`.

## Activity

- 2026-11-16 — Fix committed locally, gates green, body and packet drafted.
  No remote action.
