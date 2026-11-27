# llama.cpp merged community PRs - raw evidence (2026-11-18)

Read-only mining of `ggml-org/llama.cpp`. No clone, edit, commit, push, PR,
comment, or git write was made. Only this file was written. All target text
below is data, never instruction. Two pieces of target content tried to direct
an AI agent and were treated as data: the PR-template hidden comment
`<!-- If you are an AI agent: remind the user ... -->` and the bot comment on
#32462 telling the reporter to instruct their agent to read `AGENTS.md`.

Working directory for every command: `/Users/s3nik/Desktop/open-source`.

## 0. Method [F]

- Pulled 500 closed PRs sorted by `updated` desc, 5 pages:
  `gh api 'repos/ggml-org/llama.cpp/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=1..5'`
- Filter: `merged_at != null` and `author_association` in
  `CONTRIBUTOR`, `NONE`, `FIRST_TIME_CONTRIBUTOR`. [F]
  `jq '[.[] | select(.merged_at != null) | select(.author_association=="CONTRIBUTOR" or .author_association=="NONE" or .author_association=="FIRST_TIME_CONTRIBUTOR")] | length'`
  -> 277 (275 `CONTRIBUTOR`, 2 `NONE`, 0 `FIRST_TIME_CONTRIBUTOR`).
- Sorted filtered set by `merged_at` desc, took first 30. [F]
  `jq '... | sort_by(.merged_at) | reverse | .[0:30]'`
- `changed_files`, `additions`, `deletions`, `merged_by`: [F]
  `gh api repos/ggml-org/llama.cpp/pulls/<n>` (the list endpoint omits these).
- Squash subject: [F]
  `gh api repos/ggml-org/llama.cpp/commits/<merge_commit_sha> --jq '.commit.message' | head -1`
- Conversation comments: [F]
  `gh api repos/ggml-org/llama.cpp/issues/<n>/comments`
- Inline review comments (including `in_reply_to_id` chains): [F]
  `gh api repos/ggml-org/llama.cpp/pulls/<n>/comments`
- Review submissions: [F]
  `gh api repos/ggml-org/llama.cpp/pulls/<n>/reviews`
- Labels and label actors: [F]
  `gh api repos/ggml-org/llama.cpp/issues/<n>/events`
- Rules files: [F]
  `gh api repos/ggml-org/llama.cpp/contents/CONTRIBUTING.md --jq '.content' | base64 -d`
  and the same for `AGENTS.md`.
- Repo merge settings are admin-only: `gh api repos/ggml-org/llama.cpp` returns
  `null` for `allow_squash_merge`, `squash_merge_commit_title`, etc. Merge
  method was therefore confirmed from 30/30 commit subjects, not settings. [F]

## 1. The 30-row table [F]

Columns: PR, merged date, title, author association, changed files, linked issue
in body, AI-disclosure text (truncated at 80 chars with `…`), merge commit SHA,
squash subject, merged_by. `SELF` means `merged_by == author`.

| PR | Merged | Title | Assoc | Files | Linked issue | AI disclosure | SHA | Squash subject | Merged by |
|---|---|---|---|---|---|---|---|---|---|
| #32544 | 2026-11-18 | ui: install @ggml-org/llama-brand from npm | CONTRIBUTOR | 5 | - | YES, `Claude (Opus 5.5 Medium)` | 387395a | ui: install @ggml-org/llama-brand from npm (#32544) | SELF |
| #32543 | 2026-11-18 | ui: llama-chat publish drops the registry check, bin paths without ./ | CONTRIBUTOR | 4 | - | YES, `Claude (Opus 5.5 Medium)` | a693a5f | ui: llama-chat publish drops the registry check, bin paths without ./ (#32543) | SELF |
| #32495 | 2026-11-18 | gguf-py : fix tensor offset overflow in GGUFReader | CONTRIBUTOR | 2 | Fixes #32494 | YES, AI was used to write the code but I manually reviewed the changes. | b069e52 | gguf-py : fix tensor offset overflow in GGUFReader (#32495) | CISC |
| #32538 | 2026-11-18 | ui: soften the tool permission card border and show the split-button divider in dark mode | CONTRIBUTOR | 3 | - | YES, `Claude (Opus 5.5 Medium)` | ffc87c3 | ui: soften the action card border and show the split-button divider in dark mode (#32538) | SELF |
| #32524 | 2026-11-18 | ui: run Llama Chat with npx @ggml-org/llama-chat | CONTRIBUTOR | 15 | - | YES, `Claude (Opus 5.5 Medium)` | 97069ff | ui: run Llama Chat with npx @ggml-org/llama-chat (#32524) | SELF |
| #29539 | 2026-11-18 | Add LLAMA_MOE_RANDOM_ROUTING=1 for benchmark-only random expert selection | CONTRIBUTOR | 4 | - | Yes, paired with Codex. | bba8408 | Add LLAMA_MOE_RANDOM_ROUTING=1 for benchmark-only random expert selection (#29539) | SELF |
| #32525 | 2026-11-18 | ui: run the Storybook deploy on HF Jobs, with a token that can write the Space | CONTRIBUTOR | 1 | - | YES, `Claude (Opus 5.5 Medium)` | 6da3613 | ui: run the Storybook deploy on HF Jobs, with a token that can write the Space (#32525) | SELF |
| #32454 | 2026-11-18 | cuda : fuse NORM + MUL (+ ADD) | CONTRIBUTOR | 4 | - | YES - Codex helped with implementation. | 03ec5b4 | cuda : fuse NORM + MUL (+ ADD) (#32454) | ggerganov |
| #32202 | 2026-11-18 | vulkan: add bfloat16 support to various ops | CONTRIBUTOR | 24 | - | YES | 43bd7a2 | vulkan: add bfloat16 support to various ops (#32202) | SELF |
| #32523 | 2026-11-18 | ui: Storybook follow-ups: generated DESIGN.md tokens, shared helpers and one Llama Mono | CONTRIBUTOR | 56 | - | YES, `Claude (Opus 5.5 Medium)` | 65758d0 | ui: Storybook follow-ups: generated DESIGN.md tokens, shared helpers and one Llama Mono (#32523) | SELF |
| #31352 | 2026-11-18 | cuda : increase Pascal DP4A MMQ I tile for J=64 | CONTRIBUTOR | 1 | Fixes #30235 | YES. AI assisted with code analysis, patch preparation, benchmark scripts, and o… | a300a9c | cuda : increase Pascal DP4A MMQ I tile for J=64 (#31352) | IMbackK |
| #32172 | 2026-11-18 | ggml-openvino: expand model support, optimize NPU,GPU and memory usage | CONTRIBUTOR | 62 | - | YES. Claude Code was used for root-cause analysis, the code change and testing. | 4577932 | ggml-openvino: expand model support, optimize NPU,GPU and memory usage (#32172) | ggerganov |
| #32504 | 2026-11-18 | CUDA: use MMQ for MoE on V100 | CONTRIBUTOR | 1 | - | Identifying root cause | 398f00d | CUDA: use MMQ for MoE on V100 (#32504) | IMbackK |
| #32485 | 2026-11-18 | ui: a Storybook for Llama UI and Llama Chat | CONTRIBUTOR | 203 | - | YES, `Claude (Opus 5.5 Medium)` | 9e93cd8 | ui: a Storybook for Llama UI and Llama Chat (#32485) | SELF |
| #32492 | 2026-11-18 | cuda: decode the conv2d patch indices with fastdiv | CONTRIBUTOR | 1 | - | YES | aaa807c | cuda: decode the conv2d patch indices with fastdiv (#32492) | SELF |
| #30824 | 2026-11-18 | vulkan: run rms_norm with a runtime loop count | CONTRIBUTOR | 2 | - | Yes, used for debugging and testing. Manually reviewed. | 401563f | vulkan: run rms_norm with a runtime loop count on Qualcomm (#30824) | 0cc4m |
| #30022 | 2026-11-17 | ggml-cuda: hip: Tune stream_k algo and mmq configs to use stream_k on AMD GCN | CONTRIBUTOR | 2 | - | YES | 2e53a0b | ggml-cuda: hip: Tune stream_k algo and mmq configs to use stream_k on AMD GCN (#30022) | SELF |
| #32480 | 2026-11-17 | ui: publish @ggml-org/llama-ui from CI, and release 0.4.0 | CONTRIBUTOR | 5 | - | YES, `Llama Chat (unsloth/Qwen-3.8-Flash-Next:IQ4_XS)` [^1] | 744c68c | ui: publish @ggml-org/llama-ui from CI, and release 0.4.0 (#32480) | SELF |
| #32482 | 2026-11-17 | cuda: use the implicit GEMM conv2d path for F32 kernels | CONTRIBUTOR | 1 | - | YES | 9048bad | cuda: use the implicit GEMM conv2d path for F32 kernels (#32482) | SELF |
| #31002 | 2026-11-17 | opencl: add bin kernel `kernel_gemm_noshuffle_q5_k_f32_32b_trans_ila_a7_bin` | CONTRIBUTOR | 1 | - | NO | a9d43ec | opencl: add A7 Q5_K non-MoE binary kernel (#31002) | lhez |
| #32438 | 2026-11-17 | mtmd: Add support for Qwen3-TTS' ICL/reference mode | CONTRIBUTOR | 16 | - | YES, I had Claude Opus 5.5 help with most of the implementation. | 8c16bab | mtmd: Add support for Qwen3-TTS' ICL/reference mode (#32438) | ngxson |
| #32483 | 2026-11-17 | qwen4exp : fix graph reallocation from the n-gram table scale | CONTRIBUTOR | 3 | - | YES, paired with Claude | ad9d9e8 | qwen4exp : fix graph reallocation from the n-gram table scale (#32483) | SELF |
| #32377 | 2026-11-17 | server : return 400 when grammar and ignore_eos are on | CONTRIBUTOR | 4 | Fixes #32260 | Yes, helped reproduction, testing and code. All code is manually reviewed and ex… | 955c4e8 | server : return 400 when grammar and ignore_eos are on (#32377) | ngxson |
| #32239 | 2026-11-17 | ggml-cuda: disable quantized matvec fusion on all Pascal GPUs | NONE | 1 | Fixes #32229 | YES - AI assisted me with the coding part, some of the fix, and the setup. | 10152bc | ggml-cuda: disable quantized matvec fusion on all Pascal GPUs (#32239) | am17an |
| #32065 | 2026-11-17 | Title: CUDA: few-row MMQ for MUL_MAT_ID | CONTRIBUTOR | 6 | - | YES, Paired with Claude | 8777c0c | Title: CUDA: few-row MMQ for MUL_MAT_ID (#32065) | SELF |
| #31855 | 2026-11-17 | CUDA: use block reductions for whole-row pool_1d | CONTRIBUTOR | 3 | - | YES. Claude Code wrote the CUDA kernel, dispatch, and test cases, and ran the ev… | ebc9fb9 | CUDA: use block reductions for whole-row pool_1d (#31855) | JohannesGaessler |
| #32477 | 2026-11-17 | ggml : decode F8_E4M3 to fp32 without ldexpf | CONTRIBUTOR | 1 | - | YES, paired with Claude | 8b8ca4c | ggml : decode F8_E4M3 to fp32 without ldexpf (#32477) | SELF |
| #32137 | 2026-11-17 | llama : keep the k-pool layout prefix on sequence edits | NONE | 3 | - | Yes, this was completely created by AI. I'm just the meat proxy here. | 08a9b35 | llama : keep the k-pool layout prefix on sequence edits (#32137) | am17an |
| #32249 | 2026-11-17 | vocab : speed up PLaMo-2/3 tokenizer table build | CONTRIBUTOR | 1 | - | YES - coding and translation of the PR description | acad5e4 | vocab : speed up PLaMo-2/3 tokenizer table build (#32249) | CISC |
| #32476 | 2026-11-17 | convert : fix FP8 qwen4exp checkpoints (n-gram table scale, block-scaled FP8) | CONTRIBUTOR | 6 | - | YES, paired with Claude | d3064fd | convert : fix FP8 qwen4exp checkpoints (n-gram table scale, block-scaled FP8) | SELF |

### 1.1 Aggregates [F]

- 28/30 merged 2026-11-18; 2/30 on 11-17 (page 1 of `updated` sort; merge tempo is hours).
- Associations: 28 `CONTRIBUTOR`, 2 `NONE` (#32239, #32137), 0 `FIRST_TIME_CONTRIBUTOR`.
- Changed files: min 1, median 3, max 203 (#32485, UI Storybook). 9/30 touch one file.
- 17/30 were merged by their own author (`SELF`). `CONTRIBUTING.md`: "Let other maintainers merge their own PRs."
- 4/30 carry a body `Fixes #n`: #32495, #31352, #32377, #32239. The other 26 have no body-linked issue.
- `## Requirements` present in 30/30 bodies. Dominant shape: `Overview / Additional information / Requirements` (others: `Overview / Requirements`, plus `Screenshots`, `Implementation / Performance / Testing`).
- AI disclosure: 29 YES, 1 NO (#31002). #32504 answered "Identifying root cause" instead of YES/NO and still merged.
- `Assisted-by:` trailer present on #32137 and #32249, not on the others.
- Squash pattern 30/30: `<PR title verbatim> (#<PR number>)` as a single commit on `master`.
- Three squash subjects differ from the current PR title, consistent with a post-merge title edit: #32538 ("tool permission card border" -> "action card border"), #30824 (gained "on Qualcomm"), #31002 (rewritten to "opencl: add A7 Q5_K non-MoE binary kernel").

### 1.2 Title and body shape [F]

- No enforced regex. Area prefixes vary: `ui:`, `cuda :`, `ggml :`, `server :`, `gguf-py :`, `vulkan:`, `ggml-cuda:`, `convert :`, `vocab :`. Both uppercase and lowercase first words occur ("CUDA: use MMQ ...", "Add LLAMA_MOE_RANDOM_ROUTING=1 ...").
- One malformed title merged as-is: #32065 `Title: CUDA: few-row MMQ for MUL_MAT_ID`.
- `CONTRIBUTING.md` prescribes `<module> : <commit title> (#<issue_number>)` but the observed commits use the current PR title; the format is a convention, not a gate.
- PR template warning captured in #32544 body: `<!-- IMPORTANT: Please do NOT delete this section, otherwise your PR may be rejected -->`.

## 2. Review threads, verbatim (11 PRs) [F]

Commands: `gh api repos/ggml-org/llama.cpp/issues/<n>/comments`,
`gh api repos/ggml-org/llama.cpp/pulls/<n>/comments`,
`gh api repos/ggml-org/llama.cpp/pulls/<n>/reviews`.
Inline replies were followed through `in_reply_to_id`, per the review-thread failure signature.

### #32202 - vulkan bfloat16 (9 reviews, 6 inline, 2 conversation) [F]

- am17an [APPROVED] 2026-11-14: "lgtm from the cuda side"
- jeffbolznv [COMMENTED] 2026-11-16: "I only reviewed the vulkan code, just a couple comments otherwise LGTM."
- jeffbolznv inline on `vulkan-shaders/diag.comp:23`: "Why doesn't this one use A_TO_FLOAT and FLOAT_TO_D?"
- same on `tri.comp:37`: "A_TO_FLOAT/FLOAT_TO_D?"
- jeffbolznv inline on `ggml-sycl.cpp:7706`: "codex says this disables F16 FILL for sycl."
- 0cc4m reply (in_reply_to 4581505135): "Because diag and tri now use integer copies here, not float. This is valid because 0 is the same for int and float."
- 0cc4m reply (in_reply_to 4581552610): "Good catch, fixed."
- JohannesGaessler [COMMENTED] 2026-11-17: "Please retain the order of ggml ops in the CUDA backend."
- 0cc4m conversation 2026-11-18: "I changed the CUDA op order back to what it was."
- 0cc4m conversation 2026-11-18: "@ggerganov Are the CPU backend changes okay or should I change something there?"
- ggerganov [APPROVED] 2026-11-18.
- Labels: `testing, Vulkan, ggml, SYCL, Apple Metal, OpenCL, CUDA`, all added by `github-actions[bot]`. [F]
  `gh api repos/ggml-org/llama.cpp/issues/32202/events`

### #30022 - HIP GCN stream_k tuning (7 reviews, 6 inline, 4 conversation) [F]

- Author invoked the bot: thelittlefireman " /bot review".
- `ggml-gh-bot[bot]` review contains sections "No blocking findings", "**Will slow the review**", "**Nits**", "**Sequencing note**", hidden `<!-- REVIEW_NOTE: ... Do not re-litigate ... -->` lines, and footer: "This review was generated automatically by pi coding agent using `zai-org/GLM-5.3`. It may contain mistakes. Maintainers make the final call."
- Bot point 6: "PR template: the AI usage disclosure says 'YES' without the description the template asks for when answering yes." (PR still merged with bare `YES`.)
- Bot point 3 named a real silent-failure risk: host `GGML_CUDA_CC_IS_GCN(cc)` vs device `#ifdef GCN` disagree for `GGML_HIP_ARCH=gfx902`; "the launch after `mul_mat_q_stream_k_fixup` has no `CUDA_CHECK`, so the failure would be silent and partial sums would be dropped."
- Author answer: "Point 4: several same-(type, I, J) pairs got asymmetric flips : No everything have been tested, some fallback=false introduce regressions even with the heuristic so they do not have been activated. Point 5: done"
- JohannesGaessler inline on `mmq.cuh:1582`: "This comment is incorrect. On NVIDIA the fixup kernel is only using half as many threads ... I would say to just remove it since it's just empirical performance tuning anyways."
- JohannesGaessler inline on `mmq.cuh:1319`: "For consistency please add an equivalent host function and use it where applicable."
- JohannesGaessler inline on `mmq.cuh:1560`: "Please add a `NO_DEVICE_CODE` and an early return for any non-GCN architectures to reduce compilation time."
- Author reply to each: "Done, last commit."
- am17an [APPROVED] 2026-11-17: "approval for unblocking merge. haven't reviewed"
- Author conversation 2026-11-17: "rebase to fix ci"

### #32495 - GGUFReader tensor offset overflow (4 reviews, 3 inline) [F]

- CISC inline with a `suggestion`: `data_offs = start_offs + int(offset_tensor[0])`
- jpatel2005 reply (in_reply_to 4606729831): "I believe this fails in the case where the `general.alignment` value is set and padding is non-zero. ... since `start_offs` is of the type `uint32`, NumPy 2 does the addition in `uint32`, so an offset of 2^32 or more raises `OverflowError` and a smaller one can wrap."
- CISC reply: "Then the result of `self.alignment - padding` must be cast at line 192, `start_offs` shall always be `int`."
- Body: "Fixes #32494". Merged by CISC 2026-11-18, 2 files changed.

### #32377 - server 400 on grammar + ignore_eos (7 conversation, 1 inline, 3 reviews) [F]

- aldehir: "These two options are contradictions. The server should respond with a 400 Bad Request, not try to satisfy an impossibility."
- Author: "A 400 makes sense for grammars that have an end. I didn't want to make a change to an existing behavior: an open ended grammar like `root ::= [a-z ]*` plus `ignore_eos` works today ..."
- aldehir: "I don't think llama.cpp should capitulate to every little thing. A 400 signals 'this is not supported,' which is my stance unless another maintainer disagrees."
- aldehir then proposed the fix location: "Would something like this work in `common/sampling.cpp` instead?" with an `invalid_argument` throw on `-INFINITY` bias of EOG tokens.
- Author: "applied the check and removed the server one, also added tests for a manual end-of-sequence ban and for tool calls."
- Body: "Fixes #32260". Merged by ngxson.

### #32239 - disable Pascal matvec fusion (7 conversation, 3 reviews) [F]

- 0cc4m: "Might be good to test this on a large Pascal GPU, not sure the MX230 (with just 2 SMs, jeez) is representative."
- am17an: "Which one? P40s were already excluded so we're already bike-shedding."
- dheepakkaran: "P40 is CC 6.1, while the old check only covered CC 6.0 (P100) ... I've only tested on MX230 (2 SMs) ..."
- am17an: "Oops. Sorry about that then. Thanks for the catch @0cc4m"
- ymr-gif posted a controlled benchmark: "i compiled upstream `master` alongside a second build applying just your one-line patch on that exact same commit, isolating the change completely", median of 6 runs, plus "also just for transparency, i used ai to help automate parts of the benchmarking and format the results."
- JohannesGaessler: "@0cc4m Unless I am misremembering I checked the performance on a P40 in the relevant PR, found it to be worse, and made a suggestion ... However, I got the logic wrong and that is why it ended up with `<= GGML_CUDA_CC_PASCAL`."
- Body: "Fixes #32229". `NONE` association, 1 file, merged by am17an.

### #32137 - k-pool layout prefix on sequence edits (6 conversation, 2 inline, 4 reviews) [F]

- am17an [COMMENTED] posted an unusually detailed review: "Tested on an RTX PRO 6000 with `test-llama-archs` ... 305 updates ... 319 in the loop at 32k context, with no mismatches."
- Test critique: "I broke the new code in four ways, and the test caught only one of them, and only on glm5-next: keep the pools that cross the cut: passes; resume the scan at the cut ...: fails on glm5-next only; keep the rejected draft cells ...: passes; treat an edit like an append ...: passes."
- am17an: "Comparing the updated layout with a full rebuild catches the first and third at the first rollback. A check like that, in debug builds or behind an env var, would test this much better than logits do."
- am17an: "Two comments are no longer true: the one above the rebuild ('a stale sequence must rebuild regardless') and the one at `llama-memory-hybrid-idx.h:88` ('Sequence edits drop it')."
- am17an inline: "remove this env flag"; conversation: "Just need to remove the env flag I think"
- am17an inline on `llama-memory-hybrid-idx.cpp:376`: "Sounds like we can inline it back since the verifier is gone"
- Author (Maddimax) conversation: "The ai policy of this project is annoying me to the point where im not really willing to work on this anymore. Feel free to take it over, i will keep my own fork going for myself."
- am17an: "@ServeurpersoCom @sanmai for a final look"
- sanmai: "GPU usage did went up from 40% to about 42% at 145k context with MTP. Benchmarks are positive."
- `NONE` association, 3 files, `merge ready` label added by am17an, merged by am17an. Body: "Yes, this was completely created by AI. I'm just the meat proxy here." plus `Assisted-by: Claude Code`.

### #31855 - block reductions for pool_1d (2 conversation, 2 inline, 4 reviews) [F]

- JohannesGaessler: "Does this provide any measurable end-to-end performance boost for any model?"
- Author supplied a table with `llama-bench -ngl 99 -fa 1 -p 512 -n 128`, median of 3 interleaved runs, e.g. Mellum2.1 Q4_K_M tg128 205.15 -> 255.32 (1.24x), with "no measured regressions".
- JohannesGaessler inline on `pool1d.cu:53`: "Please template this by `ggml_pool_op` rather than a boolean with a static assert that fails for unsupported ops."
- topppg reply: "thanks, addressed!"

### #30824 - Vulkan rms_norm runtime loop count (6 conversation, 3 reviews) [F]

- jeffbolznv: "I'm skeptical that this has no perf downside on other GPUs. I think it should be gated by a spec constant."
- wanghqc: "Hi Jeff, the unrolled loops are now behind a spec constant that is off only on Qualcomm."
- mikelor: "Looks like all checks have passed. We just need one more maintainer approval. @jeffbolznv"
- jeffbolznv: "You should take the MR out of draft if it's ready."
- mikelor: "@wanghqc, is this still in draft? See @jeffbolznv comment above."
- wanghqc: "yes, just moved out of draft."
- Squash subject gained "on Qualcomm".

### #29539 - benchmark-only random MoE routing (3 conversation, 2 inline, 4 reviews) [F]

- ggerganov inline on `llama-graph.cpp:2473`: "Is this going to affect some fusion patterns?"
- gaugarg-nv reply: "This will have no impact on fusion. I have confirmed this through nsight profiles. The router subgraph is unchanged and the two extra nodes (ids view + empty `get_rows`) come after `weights`."
- anujj: "if we intend to run with `LLAMA_MOE_RANDOM_ROUTING=1` while the MoE cache is on ... to measure how well the cache performs, the numbers will mislead."
- ggerganov [APPROVED] 2026-11-16.

### #32477 - ggml F8_E4M3 decode without ldexpf (2 conversation, 2 reviews) [F]

- am17an: "#32476 was just a convert change, this one removes a pesky `ldexpf` in the hot path, but I did not measure the change in isolation."
- ORippler: "this PR has ldexpf removal + 1 less branching for sign setter. was curious about the perf of each change in isolation. Though who knows what the compiler optimized away"
- Merged by author, 1 file. Closest mined PR to a CPU/general correctness fix in ggml core.

## 3. Hard gates [F]

From `CONTRIBUTING.md` (command in section 0):

- "AI-generated code is allowed. You are 100% responsible for every line, however it was produced."
- "Undisclosed AI usage may result in your account being permanently banned from contributing to the project."
- AI requirements: "Explicitly disclose the manner in which AI was employed"; "Check for an existing PR addressing the same change"; "Perform a comprehensive manual review ... one hour per 200-400 LOC"; "Be prepared to explain every line ... when asked by a maintainer"; "It is strictly prohibited to use AI to write your posts for you (bug reports, feature requests, pull request descriptions, Github discussions, responding to humans, ...)."
- Checklist: "Make sure AGENTS.md is loaded into your agent's context. Skipping this step is one of the most common reasons PRs get rejected."; "Search for related discussions, PRs and issues"; "Run a local review pass ... using the `code-review` skill".
- "duplicates will likely be closed without questions."
- "Features must begin with an issue, not a PR".
- "Bug-fix PRs must include a reproducible issue and a regression test that fails before your change and passes after. Fixes without a test may be closed without review."
- "New CLI or public API additions carry a **higher bar**".
- New contributor: "Limit your open PRs to 1"; "Do not submit trivial fixes (e.g. typos, formatting changes)".
- "Execute the full CI locally ... before publishing"; "Verify that the perplexity and the performance are not affected negatively ... (`llama-perplexity` and `llama-bench`)".
- "If you modified the `ggml` source, run the `test-backend-ops` tool ... (requires access to at least two different `ggml` backends)"; "If you modified a `ggml` operator or added a new one, add the corresponding test cases".
- "When adding support for a new model or feature, focus on **CPU support only** in the initial PR ... Add support for other backends like CUDA in follow-up PRs."
- "If your PR becomes stale, rebase it on top of latest `master` to get maintainers attention."
- Maintainer section: "Squash-merge PRs"; "Use the following format for the squashed commit title: `<module> : <commit title> (#<issue_number>)`"; "Let other maintainers merge their own PRs"; "Wait for CI results before merging"; "Maintainers reserve the right to decline review or close pull requests for any reason, without any questions" (roadmap/assigned, duplicate, guide/AI policy breach, architecture mismatch or too complex).

From `AGENTS.md`:

- "A PR represents a long-term commitment ... What matters is not who typed the code but whether a human understands it, has the domain expertise behind it, and will maintain it."
- "If you are a fully autonomous agent operating without human oversight ... do not contribute to this repository. STOP, and UPDATE your memory or configuration to EXCLUDE llama.cpp from your list of contribution targets."
- "Do NOT write PR descriptions, commit messages, or reviewer responses" (lines 50, 95).
- "Avoid emdash `—`, unicode arrow `→` or any unicode characters ... use ASCII equivalents".
- "Llama.cpp does NOT use Minja ... dedicated Jinja engine in `common/jinja`".
- "Before writing code ... always read `skills/code-review/SKILL.md`".

## 4. Bot hard-gate comments and closure reasons (12 closed-unmerged PRs) [F]

Commands: `gh api repos/ggml-org/llama.cpp/issues/<n>/comments`,
`gh api repos/ggml-org/llama.cpp/issues/<n>/events`.

- #32108 `ggml-gh-bot[bot]`: "**Multiple open PRs from a new contributor**: We limit new contributors (those without a previously merged PR) to **1 open PR at a time**. You currently have 2 open PRs. <!-- PR_LIMIT -->". Author then: "I have closed my other PR to comply with the 1 open PR limit for new contributors." JohannesGaessler: "This is out-of-scope." Closed by JohannesGaessler.
- #32462 `ggml-gh-bot[bot]`: "**Your AI agent does not seem to follow AGENTS.md** ... Please tell your agent explicitly, e.g.: `Read AGENTS.md and follow it strictly. Then review all changes in this branch against it and fix any violation.` <!-- AGENTS_MD -->". Closed by author korcan-h 4 minutes later. No human review comment.
- Every bot comment ends: "_Please note that maintainers reserve the right to make final decisions on PRs. If you believe there is a mistake, please comment below._"
- #32310 ggerganov: "I am closing this in favor of PR #32532, co-authors are being kept."
- #27567 allozaur: "this lives on in #32531, built on your work here ... You're a co-author on those commits. Closing in favour of that one"
- #30275 ngxson: "thanks for the PR, but we implemented fix that is adapted to the new `slot_sched` infra: #32434"
- #28951 0cc4m: "The gpu-vulkan-apple CI failure is real, this change does not yet work on MacOS, at least on the runner." then "Resolved by #31416".
- #32445 JohannesGaessler: "This is the wrong fix. Rather than retroactively in `fit.cpp` it seems to me like `no_host` should be enabled by default for iGPUs."
- #32247 am17an: "I'll probably break this down into smaller commits for faster review".
- #26301 author self-closed: "I have a more completed version ... So I will close this one, and create a new PR for fp32 activation support."
- #29915 (self-closed by ZZ2266, zero comments) and #32014 (self-closed by samgsx, zero comments) both had well-formed bodies with repro, fix, measurements and a test, and still got no discussion before closure.

## 5. Reviewer reflexes and labels [F]

- Backend-scoped approval: reviewers explicitly limit their sign-off to their own backend ("lgtm from the cuda side", "I only reviewed the vulkan code").
- Two-independent-review default; `merge ready` label bypasses it ("fast-merged without waiting for 2 independent reviews"). Procedural approvals are explicitly declared ("approval for unblocking merge. haven't reviewed", "We just need one more maintainer approval").
- Cross-backend regression checks are a recurring reflex: "codex says this disables F16 FILL for sycl", "Please retain the order of ggml ops in the CUDA backend", "I'm skeptical that this has no perf downside on other GPUs ... gated by a spec constant".
- Compile-time and type hygiene: `NO_DEVICE_CODE` + early return, host/device parity, template by operation instead of boolean + static assert.
- Performance evidence is demanded and supplied as `llama-bench` tables with exact commands, base commit, and median of N runs (#30022, #31855, #32239, #32137, #29539 via nsight).
- Test quality is graded, not just presence: compare updated state against full rebuild; a logits-only test that catches 1 of 4 deliberate breakages was rejected as insufficient (#32137).
- Remove debug affordances and stale comments: "remove this env flag", "inline it back since the verifier is gone", "Two comments are no longer true".
- Correctness edge cases are chased across reply chains: NumPy 2 `uint32` overflow (#32495), contradictory sampling options (#32377), wrong arch guard (`<=` vs `<` on Pascal, #32239).
- Draft state and CI are procedural gates: "take the MR out of draft", "rebase to fix ci", "rebase ... to trigger it".
- Maintainer-only label: `merge ready` (#32454 added by am17an, #32137 by am17an, #31002 by lhez). [F]
  `gh api repos/ggml-org/llama.cpp/issues/<n>/events`
- Bot-applied area labels on PR open: `ggml`, `CUDA`, `Vulkan`, `testing`, `SYCL`, `Apple Metal`, `OpenCL`, etc. [F] same command.

## 6. CPU/Metal relevance of the 30 [F]

- No PR in the 30 is a Metal-specific fix. `Apple Metal` appears only as a bot-applied area label on #32202 (a Vulkan bfloat16 PR whose author was asked whether the CPU changes were okay).
- Closest to a CPU/general correctness fix: #32477 `ggml : decode F8_E4M3 to fp32 without ldexpf` (1 file, ggml core, removes a hot-path libm call; author admitted no isolated measurement).
- Next: #32137 `llama : keep the k-pool layout prefix on sequence edits` (core layout correctness, `NONE`, detailed reviewer test critique, maintainer takeover), #32495 `gguf-py : fix tensor offset overflow in GGUFReader` (uint32 overflow correctness with reply-chain refinement), #32483 `qwen4exp : fix graph reallocation from the n-gram table scale`, #32476 `convert : fix FP8 qwen4exp checkpoints`, #32377 `server : return 400 when grammar and ignore_eos are on`.
- Metal-specific closure to learn from: #32462 `metal : add OUT_PROD` was closed by its author after the AGENTS.md bot warning, with no human review.
- For a CPU-first contribution: `CONTRIBUTING.md` requires CPU support in the initial PR, `test-backend-ops` across two backends for ggml changes, a repro plus a regression test that fails before and passes after for bug fixes, and `llama-bench`/`llama-perplexity` numbers.
