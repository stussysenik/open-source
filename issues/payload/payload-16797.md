# payload #16797 → PR #19701 — explicit required fields in generated types

Status: published 2026-11-18 as PR #19701 against `upstream/3.x`; all gates green
on the exact tree. PR open, un-merged, MERGEABLE, 2 files.
PR: https://github.com/payloadcms/payload/pull/19701
Signed commit `c1e6558b17` on branch `fix/typescript-schema-required-promotion`,
fork `stussysenik/payload`, base `upstream/3.x` `163db4bbfc`.
Issue: https://github.com/payloadcms/payload/issues/16797
Clone `~/Desktop/payload`. Local-only overrides in the clone (`payload.db`,
`test/a11y/payload-types.ts`, `tsconfig.base.json`) stay unstaged.

## The bug

`packages/payload/src/utilities/configToJSONSchema.ts` lost explicit required
intent in two ways. `fieldIsRequired()` returned `false` for any field with
`admin.condition`, so a field with `required: true` plus the documented
`condition: () => true` GraphQL workaround generated `field?: T`. And the
`requiredFieldNames` promotion gate used the pre-computed `isRequired` boolean,
so a `typescriptSchema` callback returning `{ required: true }` could never opt
a field in — only opt out via `required: false`.

## Fix

Two lines. `fieldIsRequired()` now keeps an explicit `required: true` when a
condition is present; the suppression still applies to conditional fields that
are not explicitly required. The promotion gate is now
`(isRequired || fieldSchema.required === true) && fieldSchema.required !== false`,
so `typescriptSchema` can promote a field while the existing `required: false`
escape hatch stays intact.

Plus two cases in `configToJSONSchema.spec.ts`: a `typescriptSchema`-promoted
optional field, and an explicitly required field with `admin.condition`.

## Verification

RED first on the restored original source: 2 failed / 7 passed. Both new cases
failed with `expected ['id'] to include 'title'` — the field missing from the
`required` array. GREEN after the fix: 9/9.

Gates on the exact committed tree (`PAYLOAD_DATABASE=sqlite`, no MongoDB):

- Focused `configToJSONSchema.spec.ts`: 9 passed.
- `pnpm test:unit`: 239 files passed / 1 skipped, 2603 tests passed / 4 skipped / 0 failed.
- `pnpm build:payload`: 2/2 tasks successful (tsc declarations + swc + rollup dts).
- `pnpm exec prettier --check` on both changed files: clean.
- `pnpm exec eslint` on both changed files: 0 errors (2 pre-existing `no-explicit-any`
  warnings in source at lines 103/112, 1 ignored-spec warning).

Non-visual change — no before/after screenshots in the PR body.

## Claim check

Open, 0 comments, labels `status: needs-triage` / `stale` / `area: graphql` /
`v3`. Rechecked 2026-11-18 immediately before commit and before push: still
open, 0 comments, `gh search prs --state open "16797"` empty.

## Activity

- 2026-11-18 — Picked #16797 from the unclaimed sweep after ruling out #16684
  (tsx extension resolution, not a payload fix), #19242 (needs an adapter
  transaction decision), #16487 and #16138 (no unit seam), #17775 (Next 16 shell
  render, needs a built app), #16303 (visual fix, needs e2e + screenshots).
  #16797 has an exact code pointer and a 2-second unit spec.
- 2026-11-18 — Wrote two RED cases in `configToJSONSchema.spec.ts`. Both failed
  on unmodified `3.x` with `expected ['id'] to include 'title'`.
- 2026-11-18 — Applied the two-line fix; 9/9 GREEN. Full gates green on the
  exact tree, claim rechecked clean, committed as signed `c1e6558b17` (`%G?` = G).
- 2026-11-18 — Standing publish yes. Pushed signed `c1e6558b17` to fork
  `stussysenik/payload` branch `fix/typescript-schema-required-promotion` and
  opened PR #19701 against `payloadcms/payload:3.x` with the owner's BEFORE/FIX/AFTER
  template. PR open, un-merged, MERGEABLE.

## Learning

- 2026-11-18 — An opt-out-only schema hook needs an explicit opt-in path:
  `fieldSchema.required !== false` alone can only suppress, never promote. Adding
  `fieldSchema.required === true` to the gate preserves the escape hatch and
  makes the hook symmetric.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Step 4 — Published as PR #19701;
  complete pending maintainer review.
