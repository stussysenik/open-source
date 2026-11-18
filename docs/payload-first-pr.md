# payload — first PR shortlist (2026-11-18)

Owner picked payload on 2026-11-18 as the contribution target: fastest clean LLM-allowed median (17.7h, n=27), real Admin UI surface. Read `docs/research/2026-11-17-data-tooling-mergeability-raw.md` § payload for the latency figure and contribution conventions; this file adds only the open-issue shortlist.

**Pick: issue #19690** — document bar overflows a 375px viewport and fails axe `scrollable-region-focusable`.

## Candidates

| issue | title (short) | labels | comments | open PR? | verdict |
|---|---|---|---:|---|---|
| #19690 | Doc bar overflows 375px, clips "Created", axe `scrollable-region-focusable` | `area: ui`, `Bug` | 0 | none | **first PR** |
| #19510 | [v4] docs suggest deep imports inside Admin Panel | `created-by: Contributor`, `Payload-OSS` | 0 | none | backup (docs-only, 13 files) |
| #19481 | Armenian `hy` dates show "Loading..." | `area: ui`, `Payload-OSS` | 1 | #19493 | taken — skip |
| #19475 | `generate:importmap` crashes (undici/tsx) | `area: core`, `Payload-OSS` | 1 | none | skip — core/Node internals |
| #10045 | Firefox light/dark flicker on navigation | `status: verified`, `Bug` | 8 | unknown | skip — old, 8 comments |
| #17192 | Firefox `disabled` state hydration mismatch | `status: needs-triage`, `area: ui` | 4 | unknown | skip — triage-stage, browser-specific |

Payload has **no `good first issue` or `help wanted` label**. Its OSS-facing labels are `Payload-OSS`, `created-by: Contributor`, `area: ui`, `area: docs`. Queried those directly.

## Why #19690

- Filed 2026-11-17; zero comments and zero open PRs mention the number, `doc-controls`, or `scrollable-region-focusable`. Unclaimed.
- Repro is exact: `pnpx create-payload-app@latest -t blank`, any collection with timestamps, `/admin/collections/users/<id>`, viewport 375px. No hosted repo needed.
- Failure has a machine-checkable assertion: axe WCAG 2.1.1 rule `scrollable-region-focusable` on `.doc-controls__content`, plus clipped "Created: ..." text.
- Pure CSS/a11y fix in the Admin UI + one Playwright e2e regression test. No DB dialect, no plugin, no core type-level work.
- Highest FDE signal per hour in the queue: responsive layout, keyboard access, visual-regression harness.

Claim cost: comment on the issue to avoid a duplicate PR. Payload does not auto-assign issues.

## Gates before a PR

- All commits must be cryptographically signed. Signing is currently unset on this machine (`commit.gpgsign` off, no SSH identity loaded) — configure before any commit.
- PR template: `What? / Why? / How?`, `Fixes #19690`, before/after screenshots **or** a code diff (a diff is enough here). Link the issue.
- Tests required for bug fixes. Tests live under `test/<dir>` as `*int.spec.ts` (vitest) or `*e2e.spec.ts` (Playwright); run `pnpm dev my-test-dir`.
- Visual baselines: never commit a PNG from a screenshot tool, editor extension or AI agent — only a PNG written by the repo's own commands matches CI. Prefer the code-diff option in the PR body and avoid baseline PNGs.
- AI use is welcomed and configured (root `AGENTS.md` is the source of truth; `.agents/skills/`, hooks, Playwright MCP). No disclosure gate. You still must understand and test every change.
- Target `main` (default branch, MIT, 45,868 stars, 1,622 open issues, pushed 2026-11-17).

## Sources

- `gh api repos/payloadcms/payload` — repo facts.
- `gh api repos/payloadcms/payload/issues?state=open&labels=...` — candidate queues under `Payload-OSS`, `area: docs`, `area: ui`.
- `gh api repos/payloadcms/payload/issues/<n>` — bodies and labels for the six candidates.
- `gh api 'search/issues?q=repo:payloadcms/payload+is:pr+is:open+...'` — claim check (`19690`, `19481`, `doc-controls`, `scrollable-region-focusable`, `375`).
- `docs/research/2026-11-17-data-tooling-mergeability-raw.md:178-185` — AI policy, test layout, PR template, visual-baseline rule.
