# pydantic/logfire — public API for attributes on the current span (#674)

Status: PUBLISHED 2026-11-19. Issue
https://github.com/pydantic/logfire/issues/674, PR
https://github.com/pydantic/logfire/pull/2838 (OPEN, not draft, MERGEABLE,
un-merged), base `main`, head `stussysenik:feat/set-attributes-674`. Remote tip
`f02f584b914c39825f049957fc0c290243878d55` read back from
`git ls-remote origin`. Commit `f02f584b feat(api): set span attributes`.
Author and committer
`stussysenik <35629779+stussysenik@users.noreply.github.com>`.

## Lane

Issue #674 wants a public way to set complex attributes on the span generated
by `@logfire.instrument()`. Re-verified unclaimed immediately before the PR:
issue OPEN, only cross-reference is the closed PR #675; three open PRs matching
`set_attributes` are unrelated; `mekanbaymyradov`'s only open PR #2825 is a
different fix.

Decision: module-level `logfire.set_attributes(attributes: dict[str, Any]) ->
None` wrapping `set_user_attributes_on_raw_span(trace_api.get_current_span(),
attributes)`. Rationale: `mekanbaymyradov` proposed this exact function in the
issue; closed PR #675's review said "I think we should use the existing OTEL
APIs"; a dict matches `Span.set_attributes` so dotted keys and non-primitive
values work; with no active recording span the helper is a no-op.

## Change

7 files, +64/-3 across the SDK, `logfire_api` (runtime fallback + stubs) and
tests:
- `logfire.set_attributes` public function in `_internal/main.py`, exported from
  `logfire` and `logfire_api` (`__init__.py`, `__init__.pyi`,
  `_internal/main.pyi`).
- No-op fallback in the `logfire_api` ImportError branch.
- RED test `test_set_attributes_on_current_span` plus API-surface test.

## Evidence

- RED repro added first; `test_set_attributes_on_current_span` then passed.
- `tests/test_logfire.py` + `tests/test_logfire_api.py`: 144 passed, 2 skipped.
- `make lint`: ruff check and format pass. `uv run pyright`: 0 errors.
- `make test`: 3556 passed. The 8 failures / 8 errors are pre-existing
  environment failures (Docker unavailable, flaky socket-resource warnings),
  identical to baseline; zero `set_attributes` references in any failure.

## Review

`1 PASS — logfire.set_attributes sets complex attributes on the current span
and is a no-op without one — RED→GREEN; dict shape matches OTEL Span API and
the issue's own proposal; lint, pyright and full suite verified.`

## PR body

PR body follows the target's Summary/Validation convention (logfire has no
`PULL_REQUEST_TEMPLATE.md`). Includes the closing reference, the API rationale
citing the issue proposal and PR #675 review, and the honest full-suite
baseline note.
