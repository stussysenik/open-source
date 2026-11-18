# langfuse/langfuse #20449 — full date-range preset names

Status: published 2026-11-18 as PR https://github.com/langfuse/langfuse/pull/20456
against `main`, head `stussysenik/langfuse:fix/date-range-full-preset-name`,
commit `6dad511` (`unsigned` on GitHub; no signing key registered on this
machine). PR open, MERGEABLE, un-merged. Issue:
https://github.com/langfuse/langfuse/issues/20449 — self-filed after verifying
every existing candidate issue in `langfuse/langfuse`, `langchain-ai/langchainjs`
and `langchain-ai/langgraphjs` was either claimed by an open PR, already fixed,
or needed a design decision. Clone: `/data/langfuse-work/langfuse` (under
`~/data-storage`). Target conventions: `docs/langfuse-pr-conventions.md`.

## Lane

Pure TS helper in `web/src/utils/date-range-utils.ts`, with an existing
`clienttest` seam. No DB, network, credentials or visual surface. Two files,
+35 lines (4 code, 31 tests). `getFullTimeRangeFromAbbreviated()` only maps
abbreviations; the function's own JSDoc promises both `7d` and `last7Days`, so a
full name fell through to the view fallback.

## Change

- `rangeFromString()` accepts the input directly when it is in `allowedRanges`
  before the abbreviation lookup, so unknown names and custom ranges keep their
  behavior and a disallowed full name still falls back.
- Three regression tests: full name and abbreviation, disallowed full name,
  full name from a URL through `resolveTimeRange()`.

## Evidence

- RED on unpatched file: 2 failed, 8 passed — `expected { range: 'last1Day' } to deeply equal { range: 'last7Days' }`.
- GREEN on patched file: 10/10.
- `oxfmt --check` on both changed files: correct format.
- `pnpm --filter web run lint` (`--max-warnings 0`): pass.
- `pnpm --filter web run typecheck`: pass.
- `pnpm --filter web run test-client`: 596/598 files, 5796/5849 tests. The two
  failures are `posthog-product-analytics-region` timeouts under full-suite
  parallel load; that file passes 6/6 alone on both base and this branch
  (`/data/langfuse-work/posthog-base.log`, `posthog-fix.log`).

## Review

R1 self-review: one concern, no drive-by edits, no new abstraction, test
asserts behavior rather than mock calls. R2 adversarial verdict:
`1 PASS — full names parse and stay allowlist-bounded — RED 2 / GREEN 10;
custom `from-to` strings cannot match a preset allowlist; the only full-suite
failures reproduce as load flake outside the changed code.`

## Publishing notes

Body follows the target's own `PULL_REQUEST_TEMPLATE.md`: what/why with
`Fixes #20449`, Bug fix box, self-review box, affirmative checklist, and exact
gate numbers. No changeset (repo has none), no screenshots (no visual change).
Head repo is a personal repo rather than a GitHub fork; CI path matches a fork,
so local gates are the evidence. CLA signing is the owner's step; commit is
unsigned because this machine has no registered signing key.
