# facebookresearch: target check (2026-11-18)

Scope: read-only org sweep. Answers whether `facebookresearch` belongs on the
target shortlist. No clone, fork, push, PR or issue comment.

Evidence tags: **[F]** fetched primary source or GitHub API; **[I]** inference
from the cited facts.

## Verdict

FAIL — do not add `facebookresearch` to the shortlist. The org has code in our
AI/ML lane but no fast community-merge path, and its starter issues are stale.

## Evidence

1. FAIL — not a tracked target. `targets/shortlist.md`, `targets/issues.md` and
   `targets/matrix.md` name no facebookresearch repo; only `facebook/react`
   appears, at `targets/merge-speed.csv:30`. [F]

2. PASS — the org is active: 1,475 public repos, 38,557 followers, updated
   2026-11-12; top repos pushed 2026-11-18 (`faiss`, `sam3`, `xformers`,
   `fairchem`, `spdl`). [F] `GET https://api.github.com/orgs/facebookresearch`

3. FAIL — starter issues are stale. 104 open `good first issue` issues
   org-wide; newest is `any4#16` from 2025-07-05, most are 2020-2024, and many
   are questions rather than tasks. [F]

4. FAIL — community PR throughput is near zero. `faiss` merged 1 PR and
   `xformers` merged 0 in the 30 days to 2026-11-18. A GitHub secondary rate
   limit stopped further counts; these two are the whole sample. [F]

5. FAIL — Meta CLA required in `faiss`, `xformers`, `sam3`, `fairchem`,
   `iopath`. `faiss/CONTRIBUTING.md` also asks that significant work be
   discussed before a PR. [F] `raw.githubusercontent.com/facebookresearch/<repo>/main/CONTRIBUTING.md`

6. FAIL — the AI/ML lane we chose is elsewhere:
   `docs/research/2026-11-18-ai-inference-pr-lanes.md` points at
   vLLM/SGLang/LiteLLM, and PyTorch, torchao and ExecuTorch live in the
   `pytorch` org. [I]

## Consequence

Keep the current lanes. If a Meta-repo line is ever wanted, one substantive
CLA-signed fix in `faiss` or `sam3` is the path, with slow merge accepted.
