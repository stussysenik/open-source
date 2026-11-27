# AI/ML PR lanes: work volume, job signal, and the Apple question (2026-11-18)

Scope: read-only direction work. Answers three owner questions — is there
enough work in the inference repos, does it help the other career targets, and
is this the ideal ground for Apple and similar companies. No clone, fork, push,
PR or issue comment.

Evidence tags: **[F]** verified against a fetched primary source; **[S]**
search-result evidence; **[I]** inference from the cited facts.

## Verdicts

1 PASS — work volume is not the constraint — [S] vLLM, SGLang and LiteLLM
   together account for well over a thousand updated PRs/issues in 24 hours
   (`ai-radar` digest 2026-11-01); vLLM publishes good first issues, selected
   onboarding tasks and new model requests (`docs.vllm.ai/en/stable/contributing/`).
2 PASS — direct Baseten qualification — [S] two Baseten inference roles name
   vLLM, SGLang, TensorRT-LLM, TGI and Dynamo as prior contributions.
3 PASS — partial Perplexity overlap — [S] its AI Inference Engineer stack is
   Python, Rust, C++, PyTorch and Triton; an inference PR touches three of five.
4 FAIL — "high mergeability" is the wrong frame for vLLM — [F] its AGENTS.md
   rejects pure code-agent PRs and one-off tiny edits, and requires a human to
   defend every line, run tests, report model evals and prove non-duplication.
5 FAIL — not the ideal ground for Apple — [I] Apple's qualifying lane is MLX,
   Core ML, Metal and Swift on-device; vLLM is datacenter serving. Valeo is a
   third lane: embedded perception, C/C++ plus Python.

## 1. vLLM's contribution policy, verbatim [F]

Source: https://raw.githubusercontent.com/vllm-project/vllm/main/AGENTS.md
(fetched 2026-11-18; applies to **all** AI-assisted contributions; breach can
result in automatic banning).

- Before any PR: `gh issue view <n> --repo vllm-project/vllm --comments`, then
  two `gh pr list` searches (issue number in body, short area keywords). Open PR
  on the same fix → do not open another; a materially different approach →
  explain it in the issue.
- No one-off PRs for tiny edits: single typo, isolated style change, one mutable
  default. Mechanical cleanup only when bundled with substantive work.
- Pure code-agent PRs are **not allowed**. A human must review every changed
  line, run the relevant tests and defend the change end-to-end.
- AI-assisted PR descriptions **must** state: why this is not duplicating an
  existing PR, test commands and results, model evaluation results when output /
  accuracy / serving is affected, and that AI assistance was used.
- User-visible changes (features, CLI args, config fields, env vars, models,
  hardware, defaults, deprecations) require rendered docs in the same PR.
- Before opening a PR or requesting re-review, run the `pr-checklist` skill.
- Commit trailers: `Co-authored-by:` / `Assisted-by:` / `Generated-by:`.

Consequence [I]: the fast-merge path here is one substantive, tested fix, not a
batch of small ones. The house "human in the loop" rule and vLLM's policy are
the same rule, so no process conflict.

## 2. Company mapping

| Target | Qualifying lane | Repos named | Fit with vLLM work |
|---|---|---|---|
| Baseten | Inference performance / platform | vLLM, SGLang, TensorRT-LLM, TGI, Dynamo [S] | Direct — named in the JD |
| Perplexity | AI Inference Engineer | Python, Rust, C++, PyTorch, Triton [S] | Partial — 3 of 5 stack items |
| Apple | On-device ML on Apple silicon | MLX, Core ML, Metal, Swift [S] | Low — different systems |
| Valeo | Embedded AI / perception | C or C++, Python, embedded hardware [S] | Low — different deployment |

Apple evidence [S]: MLX is an open-source array framework for Apple silicon
with C, C++ and Swift APIs, on-device inference, Metal 4 and GPU Neural
Accelerators; WWDC26 sessions cover MLX numerical computing, distributed
training/inference and local agentic AI. Valeo evidence [S]: its graduate
embedded-AI post asks for C or C++ and Python; Valeo.ai works on computer
vision and perception.

Transferable [I]: C++/Python fundamentals, test discipline, review defence.
Not transferable [I]: GPU-serving internals do not substitute for Metal/MLX or
embedded-perception experience when the JD names those systems.

## 3. "Does it help with all the other stuff?"

- For Baseten and Perplexity: yes, directly — the repo names are in the job
  posts, and one defended PR is concrete evidence.
- For Apple and Valeo: no, not directly. A parallel MLX or embedded lane is
  needed; the C++/Python signal is shared but the systems are not.
- For the current campaign: it does not add to the TS/FDE PR record. Treat it as
  a second, deliberate lane, not an extension of the payload/vercel stream.

## 4. What else

- Pick one company lane before contributing; the three sets of repos share a
  vocabulary but not a qualification signal.
- Read the target's AGENTS.md / CONTRIBUTING.md before the first edit, as vLLM
  above makes mandatory.
- One substantive PR with tests, docs and a plain-language self-written
  description beats several small PRs — small ones are exactly what vLLM
  refuses.
- No remote action from this research.
