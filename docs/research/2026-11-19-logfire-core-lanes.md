# 2026-11-19 — logfire core-to-product contribution lanes (unclaimed, maintainer-blessed)

Verdict: three lanes survive. Ranked: **#2769** (per-span pending-span suppression),
**#801** (AutoTrace parameters + result), **#674** (public API for attributes on the
current span). All three are open, unclaimed by any open PR, and touch the SDK core.

Owner directive this run: drop the `good first issue` filter; any helpful work in the
product core counts (small features or bugs) if unclaimed and maintainer-blessed.
Source plan: `tasks/plan.md`. Prior triage read first:
`docs/research/2026-11-19-two-track-lane-triage.md` (its dead lanes are not re-reported
here). Only primary sources used: `gh` CLI against `pydantic/logfire` and the two local
records above. No clone, no PR/issue/comment written, no other file edited.

Method: `gh issue list --repo pydantic/logfire --state open --limit 200 --json ...`
returned **132 open issues** (`jq 'length'` on that output). SDK/instrumentation/config/
exporter/sampling/Pydantic/CLI candidates were mined for comment `author_association`
via `gh api repos/pydantic/logfire/issues/N/comments?per_page=100`, then each survivor was
claim-audited via `gh api repos/pydantic/logfire/issues/N/timeline?per_page=100`
(`cross-referenced` → `source.issue`, `pull_request != null`) plus
`gh search prs "<keyword>" --repo pydantic/logfire --state open` and
`gh pr list --repo pydantic/logfire --state open --search "<keyword>"`.
File seams verified via `gh api repos/pydantic/logfire/git/trees/main?recursive=1`
(the SDK package now lives under `logfire-sdk/logfire/`, with stub counterparts in
`logfire-api/logfire_api/`).

## Merge attention (applies to all three)

`gh pr list --repo pydantic/logfire --state merged --limit 100 --json author,mergedAt,createdAt,title`
→ 100 merged PRs spanning **2026-10-26 → 2026-11-18** (same command, min/max `mergedAt`).
Excluding core-team authors (`alexmojaki`, `samuelcolvin`, `Kludex`, `Viicos`,
`adriangb`, `dmontagu`), **63 community PRs** merged: **median 14.6 h**,
**47/63 ≤ 24 h**, **54/63 (85.7%) ≤ 72 h** (Python `statistics.median` over the same
JSON). Answer: yes — attention within ~3 days is the norm, not a gamble.

---

## 1. #2769 — Allow skipping the pending span for individual spans, for durable execution replays

1. **Issue metadata.** `gh issue view 2769 --repo pydantic/logfire --json number,title,labels,createdAt,updatedAt,comments`
   → no labels; created **2026-11-09T23:34:35Z**; updated **2026-11-13T17:03:55Z**;
   **2 comments**. (Issued 10 days before this report.)
2. **Maintainer consensus — present, but read the nuance.** `gh api repos/pydantic/logfire/issues/2769/comments?per_page=100`
   → `[CONTRIBUTOR] alexmojaki @ 2026-11-10`: *"This isn't process-wide, you could use it
   with local=True: https://pydantic.dev/docs/logfire/manage/different-configurations/"*.
   That is concrete direction from the de facto SDK lead (`author_association=CONTRIBUTOR`,
   not `MEMBER`; same account writes the directives and "go ahead" approvals in #1689 and
   #1034 — `gh api repos/pydantic/logfire/issues/1689/comments` and `/1034/comments`).
   **Flag:** it proposes a workaround, not an explicit "PR welcome"; the second commenter
   (`[NONE] sangkyoonnam`, 2026-11-13) refutes it with a local repro (pending records on
   replay still leak, custom scrubbing/processors not applied to a separate local
   instance) and proposes a span attribute. No explicit maintainer endorsement of that
   attribute yet. Consensus strength: **medium**.
3. **Claim audit — unclaimed.** `gh api repos/pydantic/logfire/issues/2769/timeline?per_page=100`
   → **zero** `cross-referenced` PRs. `gh search prs "pending span" --repo pydantic/logfire --state open`
   → only #2782 (URL scrubbing) and #2615 (pagination); `"durable"` → only #2389
   (agent_control). `gh pr list --repo pydantic/logfire --state open --search "pending_span"`
   and `--search "span_type"` → **empty**. Collision risk to note: `sangkyoonnam` says
   *"I have it locally as `logfire.disable_pending_span`"* (comments API above) — no PR,
   but a second party has a working patch.
4. **Why core.** The span-processing pipeline itself: `PendingSpanProcessor.on_start`
   (`logfire-sdk/logfire/_internal/exporters/remove_pending.py`), span attribute overwrite
   in `_ProxyTracer.start_span` (`logfire-sdk/logfire/_internal/main.py`), attribute
   constants (`logfire-sdk/logfire/_internal/constants.py`), config surface
   (`AdvancedOptions(pending_spans=False)` in `.../_internal/config.py`). Wrong behavior
   leaves orphan `pending_span` rows in live view and inflates usage. Paths from
   `gh api repos/pydantic/logfire/git/trees/main?recursive=1` filtered for
   `pending|processor`.
5. **Scope estimate — ≤ half a day.** The commenter's own description: *"a constant and a
   two-line early return"* (comments API above). Test seam `tests/exporters/test_remove_pending.py`;
   stub seam `logfire-api/logfire_api/_internal/exporters/remove_pending.pyi` (same tree
   command). Smallest first PR: add `logfire.disable_pending_span` constant, early return
   in `on_start`, one regression test, regenerate stub.
6. **Merge attention.** Median 14.6 h community merge; 85.7% within 72 h (stats above).

**Why this one:** smallest genuinely core SDK change in the queue (constant + early
return), filed 10 days ago, with zero open PR against it.

---

## 2. #801 — AutoTrace add parameters and result

1. **Issue metadata.** `gh issue view 801 --repo pydantic/logfire --json number,title,labels,createdAt,updatedAt,comments`
   → label **Feature Request**; created **2025-01-16T08:38:57Z**; updated
   **2025-01-20T12:12:51Z**; **2 comments**.
2. **Maintainer consensus — strongest in the pool.** `gh api repos/pydantic/logfire/issues/801/comments?per_page=100`
   → `[MEMBER] Kludex @ 2025-01-20`: *"We need to work on this feature. It would be
   opt-in, since it's a lot of data."* Explicit "we need to work on this" **and** a
   concrete design constraint (opt-in). No maintainer has retracted it. **Flag:** stale
   for ~22 months (updated date above), so confirm appetite before investing a day.
3. **Claim audit — unclaimed.** `gh api repos/pydantic/logfire/issues/801/timeline?per_page=100`
   → **zero** `cross-referenced` PRs. `gh search prs "auto tracing" --repo pydantic/logfire --state open`
   and `"install_auto_tracing"` → only #2326 ("Skills: coexist with existing
   OpenTelemetry"), not a parameters/result implementation. `gh pr list --repo
   pydantic/logfire --state open --search "parameters"` and `--search "return value"` →
   no AutoTrace capture PR. Unclaimed.
4. **Why core.** Auto-tracing is a first-class SDK surface (`logfire.install_auto_tracing`).
   Seams: `logfire-sdk/logfire/_internal/auto_trace/rewrite_ast.py`, `import_hook.py`,
   `types.py`, plus `ast_utils.py`; tests `tests/test_auto_trace.py` and
   `tests/auto_trace_samples/` (incl. `param_spec.py`). Paths from
   `gh api repos/pydantic/logfire/git/trees/main?recursive=1` filtered for `auto_trace`.
5. **Scope estimate — borderline half a day.** AST instrumentation must capture call
   arguments and return values behind an opt-in flag, then scrub/serialize them; expect
   ~4–8 h for a focused first PR, not a two-line fix. Reasonable decomposition: land
   argument capture first, result capture second, as separate PRs.
6. **Merge attention.** Median 14.6 h community merge; 85.7% within 72 h (stats above).

**Why this one:** the only lane with an explicit `MEMBER` "We need to work on this
feature" mandate on a core SDK surface, still with no PR attached.

---

## 3. #674 — API access to the span generated by the @logfire.instrument() decorator

1. **Issue metadata.** `gh issue view 674 --repo pydantic/logfire --json number,title,labels,createdAt,updatedAt,comments`
   → label **Feature Request**; created **2024-12-13T20:53:18Z**; updated
   **2026-10-08T18:52:25Z**; **2 comments**.
2. **Maintainer consensus — explicit want, never prioritised.** `gh api repos/pydantic/logfire/issues/674/comments?per_page=100`
   → `[CONTRIBUTOR] alexmojaki @ 2025-05-29`: *"We've wanted to work on this but haven't
   been able to prioritise it. There's 2 workarounds: 1. Use `with logfire.span` instead.
   2. `from logfire._internal.main import set_user_attributes_on_raw_span` to set complex
   attributes on OTel spans."* Literal "we've wanted to work on this" = work is wanted.
   **Flag:** the latest comment (`[CONTRIBUTOR] mekanbaymyradov`, 2026-10-08) proposes a
   concrete small API — `set_attributes(attributes: dict[str, Any])` wrapping the helper
   on OTel's current span — and asks *"if you'd accept a PR"*; **no maintainer reply**.
   Consensus strength: medium (wanting is recorded; approval of this exact design is not).
3. **Claim audit — unclaimed.** `gh api repos/pydantic/logfire/issues/674/timeline?per_page=100`
   → one `cross-referenced` PR: **#675 CLOSED, `mergedAt=null`, closed 2025-01-07**
   (`gh pr view 675 --repo pydantic/logfire --json state,mergedAt,closedAt,body` — an older,
   heavier design that tracked open `LogfireSpan` objects). No open PR. `gh search prs
   "current span" --repo pydantic/logfire --state open` and `"get_current_span"` → no
   matching API PR; `gh pr list --repo pydantic/logfire --state open --search
   "set_attribute"` → only #2499 (docs). Unclaimed; one contributor has signalled intent
   but filed nothing.
4. **Why core.** Public SDK API for structured/non-primitive attributes on the active
   span — the gap between OTel's primitive-only `get_current_span().set_attribute()` and
   Logfire's internal encoder. Seams: `logfire-sdk/logfire/_internal/main.py`
   (`set_user_attributes_on_raw_span`), `logfire-sdk/logfire/__init__.py` (export),
   stub `logfire-api/logfire_api/__init__.pyi`; tests under `tests/`. Paths from
   `gh api repos/pydantic/logfire/git/trees/main?recursive=1`.
5. **Scope estimate — ≤ half a day.** The 2026-10-08 proposal is a thin wrapper plus
   public export, stub, and tests; ~2–4 h. Prior PR #675 shows the *heavier* design to
   avoid (tracking open spans); the new proposal explicitly avoids it.
6. **Merge attention.** Median 14.6 h community merge; 85.7% within 72 h (stats above).

**Why this one:** "we've wanted to work on this" plus a ready-made small API design, and
the only prior attempt closed unmerged — clean runway for a first-time contributor.

---

## Excluded this run (with evidence, so they are not re-reported)

Previously dead, re-confirmed: #2706, #1516 (prior triage doc, lines 29–39); timeline
recheck `gh api repos/pydantic/logfire/issues/2706/timeline?per_page=100` → no PR,
`#1516/timeline` → only #1676 closed. #2549→#2585 OPEN, #1737→#2086 OPEN,
#1059→#2449 OPEN, #972→#1464 OPEN, #939→#1745 OPEN, #923→#1746 OPEN
(`gh pr view <N> --repo pydantic/logfire --json state` → all `OPEN`; dead-lane list in
prior triage doc lines 45–75).

Newly excluded because an open PR claims them (issue timeline `cross-referenced`, via
`gh api repos/pydantic/logfire/issues/N/timeline?per_page=100`):

| Issue | Blocking open PR | Issue | Blocking open PR |
|---|---|---|---|
| #948 | #2662 | #1441 | #2641 |
| #1034 | #2650 | #2700 | #2702 |
| #1608 | #2615 | #2234 | #2258 |
| #1332 | #2608 | #1689 | #2109 |
| #1058 | #2712 | #2343 | #2349 |
| #2530 | #2533 | #2223 | #2225 |
| #2164 | #2232 | #2239 | #2243 / #2447 |

Also excluded: **#1908** (extending `instrument_claude_agent_sdk`) — maintainer says
*"I think start with a couple of small PRs"* (`gh api .../issues/1908/comments`), but the
issue is a 12-item planning inventory and open PRs #2639 / #2699 already implement two
of its items (`gh search prs "claude agent" --repo pydantic/logfire --state open`);
collision risk and no single small lane. **#382** (Pydantic plugin slow on big models) —
maintainer `samuelcolvin` says *"We should make it easier to skip parts or a model, or
only send input or validated data, or just errors"* (`gh api .../issues/382/comments`,
`author_association=MEMBER`) and it is unclaimed, but the design is unresolved across
four options and the issue has been stale since 2024-11-13 (`gh issue view 382`) — over
half a day for a first-time contributor. **#136** (TLS/insecure config) — Kludex said
*"Yep, PR is welcome! :)"* in 2024, but the thread settled on an env-var workaround and
has been stale since 2024-08-01 (`gh api .../issues/136/comments`; `gh issue view 136`).
