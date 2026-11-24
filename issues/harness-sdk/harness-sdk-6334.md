# harness-sdk #6334 — AgentSkills duplicates `<available_skills>` after a state reset

Status: published 2026-11-24 as PR
https://github.com/strands-agents/harness-sdk/pull/6514 on owner yes — branch
`fix/skills-idempotent-injection`, commit `712aa1e`, base `main`. No issue comment
or review reply.
Issue: https://github.com/strands-agents/harness-sdk/issues/6334
Repo: `strands-agents/harness-sdk`, default `main`. Clone `~/Desktop/harness-sdk`,
local identity `stussysenik`. Filed by `strandly-the-agent` from a prompt-caching
audit of `main`; `## Human Overview` in the issue is intentionally blank per
`team/AI_USAGE_POLICY.md`.

## Claim and ownership

`ishtiaq-ahmed-dev` commented 2026-11-19: "I'd like to pick this up, if that's OK
with the team." He prefers the broader fix — restoring the system prompt at the
three reset sites (`_AgentAsTool._reset_agent_state`, Swarm node reset, Graph
`reset_on_revisit`) — which would also cover other plugins that record prompt
edits in `state`, and was waiting for a go-ahead. Another agent stashed this lane
as "abandoned #6334 exploration (claimant active)". The owner overrode that
decision this turn: publish the local fix anyway and mention the claimant in the
PR, without waiting on him. The PR names him and his preferred approach in
`## Additional Details`; no issue comment or reviewer reply was posted.

## Root cause

`AgentSkills._on_before_invocation` remembers the injected block in
`agent.state["last_injected_xml"]` and removes the block with that text before
appending a new one. Five paths reset state without touching the system prompt:
`as_tool()` (default `preserve_context=False`), `tools=[agent]`, Swarm node reset,
Graph `reset_on_revisit`, and `load_snapshot(preset="session")`. The bookkeeping
is gone, so each call appends another `<available_skills>` block (~139 chars),
growing every request and defeating prefix-cache reuse.

## Repro

`/tmp/opencode/repro6334.py` — fake model records `system_prompt_content`, no
network. Seven rows: the five reported paths plus two controls
(`as_tool(preserve_context=True)`, `load_snapshot(include=["system_prompt"])`).

- Before: `[1, 2, 3, 4]` on the four-call paths; controls `[1, 1, 1, 1]`
- After: every row `[1, 1, 1, 1]` with constant system-prompt chars
- New regression `test_state_reset_does_not_accumulate_skill_blocks`: RED before
  the fix (two assertions), GREEN after

## Fix

One content filter in `strands-py/src/strands/vended_plugins/skills/agent_skills.py`:

```python
# State may be reset between calls; match on content so a stale block is still removed.
blocks = [b for b in blocks if b != {"text": skills_xml}]
```

Covers all five paths, leaves the persisted `session` snapshot format and reset
semantics alone. 2 files, +21/−0 (source +2, regression test +19).

## Gates on the exact tree

- Focused regression — 1 passed, 72 deselected
- `pytest tests/strands/vended_plugins/skills/` — 149 passed
- 7-path repro — GREEN on all 7 rows
- `ruff check` + `ruff format --check` — exit 0
- Full suite — 16 failed / 7353 passed / 27 errors vs clean-`main` baseline
  17 failed / 7351 passed / 27 errors; the only delta is a flaky concurrency test
  that passed with the fix, no new failures (`withfix6334.log`, `baseline6334.log`)
- `hatch run prepare` — not run (hatch absent on PATH); its check steps run directly

Pre-commit hook warned only about pre-existing file sizes (579 / 1048 lines).

## Publishing

Fork `stussysenik/harness-sdk`; branch pushed by explicit refspec and tip read
back at `712aa1ecde6af2c61d5c90ba3632fe77d156f1d3`, GitHub `verified: true`.
PR #6514 read back OPEN, base `main`, head `fix/skills-idempotent-injection`,
title `fix(skills): avoid duplicate skill blocks`; `## Human Overview` left blank
for a human, `Resolves #6334`, claimant named in `## Additional Details`.
PR #6511 (#6321) left untouched — no duplicate. Bodies follow the target
template: `docs/harness-sdk-conventions.md`, verbatim evidence
`docs/research/2026-11-24-harness-sdk-merged-prs.md`.
