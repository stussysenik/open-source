# vLLM first-PR candidate triage (2026-11-18)

Scope: read-only GitHub and docs triage for the Mac-only vLLM lane. No clone,
fork, push, PR or issue comment. **[F]** = verified via the cited command/URL.

## Verdicts

1 PASS — the live outsider lane is Rust Frontend / Frontend bugfixes [F]: four
   `CONTRIBUTOR` Rust-Frontend bugfixes merged on 2026-11-18 (#66998, #66988,
   #65915, #68253). `cargo 1.93.1` is installed locally.
2 FAIL — #41437 (macOS arm64 build broken) is already fixed [F]: three
   commenters verified builds on macOS ARM after #41387; current `main`
   `csrc/cpu/cpu_types_arm.hpp:504` carries
   `explicit FP32Vec16(const BF16Vec32&, int) : Base() {}`. Stale bot marked the
   issue 2026-10-28. Do not touch.
3 FAIL — #63507 → open PR #63508; #51283 → open PR #51306; #64341 → open PR
   #64343 [F]. All taken.
4 PASS — #68343 is the only clean candidate found [F]: no open PR references
   it. Rust `NixlStats` has 7 fields under `#[serde(deny_unknown_fields)]`;
   Python `NixlKVConnectorStats.to_dict()` emits 9. Missing:
   `num_failed_handshakes`, `num_notifications_after_expiry`. A serde
   deserialization unit test runs on a Mac without a GPU.
5 FAIL — #50856 is a one-line recipe deletion [F]. vLLM bans one-off tiny
   edits; skip unless bundled into a systematic recipe sweep.

## Candidate: vLLM #68343

- Issue: https://github.com/vllm-project/vllm/issues/68343 (labels `bug`,
  `kv-connector`, `rust`; opened 2026-11-18).
- File: `rust/src/engine-core-client/src/protocol/stats.rs` (7-field struct).
- Fix under consideration: add the two missing fields plus a regression test
  that deserializes the nine-field Python payload into `NixlStats`.
- Gates before any edit: re-check open PRs immediately; read `rust/AGENTS.md`;
  confirm the struct on current `main`; run the affected crate's `cargo test`;
  watch the reporter's "I can prepare a PR" note for a competing PR.
- Risk: the reporter reproduced on an H200 P/D deployment with a custom image.
  Local validation is the serde contract only, not real NIXL traffic. State
  that gap plainly in the PR body.

## Rules pointer

The vLLM AGENTS.md, contributing guide, `pr-checklist`, `tests/AGENTS.md` and
`csrc/AGENTS.md` were fetched 2026-11-18; see
`docs/research/2026-11-18-ai-inference-pr-lanes.md`.
