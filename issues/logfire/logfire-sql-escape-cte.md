# pydantic/logfire — escaped quotes in SQL literals break CTE counting

Status: LOCAL FIX 2026-11-19, publish held on owner yes. Self-found bug; no
upstream issue filed. Branch `fix/sql-escape-cte-count` off `origin/main`
(`9aa221b0`) in `/Users/senik/Desktop/logfire`, local commit pending. No fork
push, PR, issue or reviewer reply.

## Lane

Pure-logic bug in `logfire-sdk/logfire/_internal/db_statement_summary.py`.
`message_from_db_statement()` summarizes long SQL queries; CTE counting runs
`outside_parentheses()` over the CTE clause to find `<table> AS` at depth 0.
A backslash-escaped single quote inside a CTE literal (`'it\'s'`) was read as a
closing quote, so the parser stayed in-quote, never unwound the first CTE's
parenthesis depth, and missed every later CTE.

Claim audited 2026-11-19: `gh search prs --repo pydantic/logfire --state open -- "outside_parentheses"` and `"db statement summary"` empty; CTE search returns only unrelated PRs. No open issue or PR covers it.

## Change

- `outside_parentheses()`: track an `escaped` flag; inside a single-quoted
  literal a backslash consumes the next character without toggling quote state.
  Double-quoted and backtick identifiers are unchanged — they escape by
  doubling, not by backslash — so the rule stays narrow.
- One RED test in `tests/test_db_statement_summary.py`:
  `test_ctes_with_escaped_quotes_in_literals` asserts the escaped query matches
  the control query's `[2 CTEs]` summary.

Diff: +14 / −2 across two files.

## Evidence

- RED repro (before fix): escaped query →
  `'WITH foo AS (…) SELECT * FROM bar WHERE …'` (1 CTE); control →
  `'WITH …[2 CTEs] SELECT * FROM bar WHERE …'` (2 CTEs). RED test run:
  1 failed, 29 passed.
- GREEN: 30 passed in `tests/test_db_statement_summary.py`.
- `make lint`: pass (ruff check clean; 299 files formatted).
- `uv run pyright`: 0 errors, 0 warnings (2 informational).
- Full suite not run: environment-flaky (Docker + socket warnings). The change
  is isolated to a private function called only in this module, fully covered
  by the focused test file.

## Review

`1 PASS — a backslash-escaped quote inside a CTE literal no longer suppresses
the count of later CTEs — RED→GREEN, the 29 existing tests are unchanged, lint
and pyright clean. The single-quote-only rule is stated in a one-line comment
because the other two quote types escape by doubling.`
