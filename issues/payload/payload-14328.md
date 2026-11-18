# payload #14328 → PR #19702 — form-builder email table no longer wrapped in a paragraph

Status: published 2026-11-18 as PR #19702 against `upstream/3.x`; all gates green
on the exact tree. PR open, un-merged, 2 files.
PR: https://github.com/payloadcms/payload/pull/19702
Signed commit `a4caba3612` on branch `fix/form-builder-table-paragraph`,
fork `stussysenik/payload`, base `upstream/3.x` `163db4bbfc`.
Issue: https://github.com/payloadcms/payload/issues/14328
Clone `~/Desktop/payload`. Local-only overrides in the clone (`payload.db`,
`test/a11y/payload-types.ts`, `tsconfig.base.json`) stay unstaged.

## The bug

`{{*:table}}` in a form submission email expands to a block-level `<table>`
inside a text node. `replaceDoubleCurlys()` returns the table HTML from the text
converter, but `ParagraphHTMLConverter` then wraps the whole paragraph in `<p>`,
so the email ships `<p><table>...</table></p>` — invalid HTML (a `<p>` cannot
contain a block element) that breaks email styling.

## Fix

Five lines in `packages/plugin-form-builder/src/utilities/lexical/converters/paragraph.ts`:
if the serialized children contain the generated `<table>`, return them without
the `<p>` wrapper. A literal user-typed `<table>` cannot trigger this — the text
converter runs `escapeHTML` first, so `<table` only appears from the variable
expansion. Ordinary paragraph text keeps its `<p>` wrapper.

Plus `serializeLexical.spec.ts`: a `{{*:table}}` paragraph and a control case for
normal text.

## Verification

RED first on unmodified `3.x`: 1 failed / 1 passed. The table case produced
`<p><table>...</table></p>`; the control case passed. GREEN after the fix: 2/2.

Gates on the exact committed tree (`PAYLOAD_DATABASE=sqlite`, no MongoDB):

- Focused `serializeLexical.spec.ts`: 2 passed.
- `pnpm test:unit`: 240 files passed / 1 skipped, 2603 tests passed / 4 skipped / 0 failed.
- `pnpm --filter @payloadcms/plugin-form-builder build`: clean, 75 files compiled.
- `pnpm exec prettier --check` on both changed files: clean.
- `pnpm exec eslint` on both changed files: 0 errors (1 pre-existing `no-explicit-any`
  warning in source, 1 ignored-spec warning).

Non-visual change (email HTML output) — no before/after screenshots in the PR body.

## Claim check

Open, 0 comments, no labels. Rechecked 2026-11-18 live immediately before commit
and before push: still open, 0 comments, no open PR references it.

## Candidates ruled out this session

- #19697 — duplicate viewport meta in admin `<head>`: v4-only. The `packages/ui/src/layouts/Root/*`
  path and `getViewportMeta` do not exist on `upstream/3.x`, so it cannot be fixed there.
- #17929 — `?joins=false` iterated as a string: claimed by open PRs #17962 and #18053.
- #17858 / #17896 / #17738 / #18246 all claimed by open PRs.
- #14550 — `preview` global admin option: invalid, `preview` still exists at
  `globals/config/types.ts:246` and `collections/config/types.ts:569`.
- #16401 — Unicode JSON query values: claimed by open PR #16436.
- #14682 — `verifyEmail` throwing vs returning false: breaking API decision.

## Activity

- 2026-11-18 — Picked #14328 from the corrected unclaimed sweep (93 zero-comment
  unclaimed issues after rebuilding the claim map from all 1012 open PRs; the
  500-PR cap and an array-vs-count bug in `comments` had skewed the first sweep).
  Verified the bug on `3.x`, fixed it, shipped PR #19702.
