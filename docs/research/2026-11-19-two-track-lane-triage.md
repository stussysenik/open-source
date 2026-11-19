# 2026-11-19 — two-track lane triage: langfuse-python + logfire

Verdict: no unclaimed, locally reproducible, in-scope bug lane remains in either
track. Pause library-bug pickup; the owner picks the next route.

Source plan: `tasks/plan.md`. Owner directive 2026-11-19: "continue working on
langfuse ... work on logfire and langfuse". No PR, merge, reply or issue comment
was made. No GitHub fork created. Both clones left clean on `main`.

## langfuse-python

- **#20340** (`get_prompt(max_retries=0)` still retries) — fixed on main by PR
  #1974, commit `2cea520` (`fix(prompts): stop multiplying retries in get_prompt
  and media uploads`). The plan's "unclaimed" read was a body-mention false
  positive. Dead.
- **#1799** (`shutdown()` blocks on the score queue) — empirically dead on
  5.2.0. Repro at `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/repro_1799.py`
  printed: `same manager: True`, `b manager _shutdown: True`, `Score dropped:
  Langfuse client has been shut down.`, `queue unfinished: 0`, `RETURNED:
  b.shutdown completed without hanging` (exit 0). The `_shutdown` guard at
  `resource_manager.py:495-500` drops scores after teardown; fix PRs #1800 and
  #1826 are both closed unmerged. Dead.
- **Queue shape:** 10 open bugs, every one linked to a PR. Only 3 open issues
  have no linked PR — #1855 (httpx2 migration), #1716 (multi-OTLP feature),
  #91 (meta). All feature/discussion. No bug.

## logfire

- **#2706** (EU-region OAuth resource stays on US host) — targets the
  closed-source hosted server. `gateway_auth.py` has `resource` but no "Switch
  to EU" seam in the SDK. Dead.
- **#1516** (`@validate_call` body exception logged as a validation error) —
  real and locally reproduced. RED test in `tests/test_pydantic_plugin.py`:
  `record='all'` → `Pydantic call validate_python raised RuntimeError`;
  `record='failure'` → `Validation on call raised RuntimeError`. Maintainer
  Viicos: the clean fix requires `@validate_call` to validate arguments first
  and only then call the wrapped function; skipping the exception path would
  drop real validation exceptions. Prior PR #1676 closed stale. Blocked
  upstream in Pydantic, not in logfire. Test reverted; clone clean.
- **#2728** — maintainer redirects to `opentelemetry-instrumentation-google-genai`.
- **#2512** — code lives in archived `pydantic-ai-gateway`; no seam in the clone.
- **#2401** — UX still under debate; **#2434 / #2810** need upstream or server
  support; **#2185** is a metrics discussion; **#1572** is a large-JSON perf
  issue.
- **#2549** (Anthropic raw/streaming response not recorded) — open PR #2585.
- **#1737** (Anthropic extended thinking not captured) — open PR #2086.
- **Queue shape:** 98 open issues have no linked PR; the recent list is mostly
  UI, feature and dashboard work. No unclaimed SDK bug.

## Verdict

1 PASS — lane triage complete, both tracks exhausted, no repo left dirty.
Evidence: the repro transcript above, `gh api` claim scans (`-linked:pr`), and
the open-PR checks recorded per issue.

Fork: switch to a Rust entry with a real outsider lane — `apache/arrow-rs`
(74.5 h median, 33.8% <24 h, 9 `help wanted`, AI disclosure allowed, ICLA),
per `docs/research/2026-11-19-olap-peer-repos.md`. Alternative: keep scanning
logfire's 98 feature issues for one with maintainer consensus.

## 2026-11-19 addendum — logfire labeled entry points

The "keep scanning" alternative is closed too. `gh issue list --repo
pydantic/logfire --state open --label "good first issue"` returns exactly four
items, and all four are claimed by open PRs:

- #1059 urllib3 instrumentation → PR #2449 OPEN (earlier #1744 and #2037 both
  closed unmerged)
- #972 Celery client-side tracing docs → PR #1464 OPEN (#1463 closed)
- #939 asyncio instrumentation docs → PR #1745 OPEN
- #923 Django Ninja traceback → PR #1746 OPEN

`help wanted` returns zero items in logfire; `good first issue` returns zero in
langfuse. No unclaimed labeled entry point remains in either track. Verdict
unchanged: no agent-doable lane.
