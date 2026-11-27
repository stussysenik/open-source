# llama.cpp target switch and Mac setup (2026-11-18)

Scope: decision record for leaving vLLM and adopting `ggml-org/llama.cpp`.
Read-only GitHub/docs plus local toolchain checks; no clone, code, commit,
push or PR at the time of writing.

## Verdicts

1 PASS — llama.cpp builds natively on Mac: CPU is the default backend, Metal
   is enabled by default on macOS, Accelerate BLAS is on by default
   (`docs/build.md`). Local: cmake 4.3.3, Apple clang 21, 32 GB RAM, 29 GiB
   free.
2 PASS — AI-generated code is allowed with disclosure (`CONTRIBUTING.md`,
   `AGENTS.md`). Duplicate check, manual review around one hour per 200-400
   LOC, and the ability to explain every line are mandatory.
3 FAIL — an agent must not write PR descriptions, commit messages or reviewer
   replies; no commit, push or PR without explicit human approval; a fully
   autonomous agent is told to STOP and exclude this repo. We operate with
   human oversight, so the owner owns all prose and the publish gate.
4 PASS — outsider merge lane is active: 15 `CONTRIBUTOR` PRs merged
   2026-11-16 to 11-18 (WebGPU flash-attention masks, Vulkan bfloat16,
   ggml-openvino, UI, models). New issues open daily.
5 FAIL — LLVM is not an alternative for AI work: its AI policy forbids AI on
   `good first issue`, requires `Assisted-by:` trailers and full human review;
   its 12 open GFIs are compiler/codegen tasks.
6 FAIL — vLLM has no clean Mac-testable issue left: #41437 already fixed,
   #63507/#51283/#64341 have open PRs, #68343's reporter may submit a PR.

## Rules that bind us

- Read `AGENTS.md` before any edit (`CONTRIBUTING.md` checklist) and
  `skills/code-review/SKILL.md` before writing code.
- Bug-fix PRs need a reproducible issue and a regression test failing before
  and passing after. Features need an issue first. New contributors: one open
  PR max, no trivial fixes.
- CPU support first for new models or features; other backends in follow-ups.
- ggml changes: run `test-backend-ops` across two backends; new ops need test
  cases. Full CI locally; check perplexity and perf with `llama-perplexity`
  and `llama-bench`.
- Code: ASCII only (no emdash, arrow, or other unicode), snake_case, four
  spaces, short comments, no redundant comments, no Minja. llama.cpp has its
  own Jinja engine in `common/jinja`.
- If the agent writes a commit, use `Assisted-by: <assistant name>`, never
  `Co-authored-by:`. The owner writes all prose.

## Mac build (from `docs/build.md`)

```bash
cd ~/Desktop
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
cmake -B build
cmake --build build --config Release -j 8
```

Metal is on by default; `-DGGML_METAL=OFF` gives a pure CPU build.
Accelerate is enabled by default on Mac.

## Why this target

Core C/C++ inference (ggml), relevant to Baseten/Perplexity inference roles,
Apple through Metal, and Valeo through C++. Fresh issues and daily outsider
merges, with a Mac-testable CPU/Metal lane.
