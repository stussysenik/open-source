# payload #16477 → PR #19703 — pasted `<hr>` imports as the registered node

Status: published 2026-11-18 as PR #19703 against `upstream/3.x`; all gates green
on the exact tree. PR open, un-merged, 2 files.
PR: https://github.com/payloadcms/payload/pull/19703
Signed commit `2145733251` on branch `fix/horizontal-rule-paste-import-dom`,
fork `stussysenik/payload`, base `upstream/3.x` `163db4bbfc`.
Issue: https://github.com/payloadcms/payload/issues/16477
Clone `~/Desktop/payload`. Local-only overrides in the clone (`payload.db`,
`test/a11y/payload-types.ts`, `tsconfig.base.json`) stay unstaged.

## The bug

`HorizontalRuleFeature` registers the client `HorizontalRuleNode` (a subclass of
`HorizontalRuleServerNode`) with Lexical. The client class is missing an
`importDOM()` override, so it inherits the server class's map. That map's `<hr>`
conversion calls `$createHorizontalRuleServerNode()`, constructing a bare
`HorizontalRuleServerNode`. Lexical's `errorOnTypeKlassMismatch` requires every
new node's constructor to match the class registered for its `type` string, so
constructing the server node throws
`Create node: Type horizontalrule in node HorizontalRuleServerNode does not
match registered node HorizontalRuleNode with the same type` and the paste is
dropped. The issue reporter blamed a duplicate bare class from the lexical
proxy, but that proxy is exported and never registered — the stack trace and
the RED test both pin the mismatch on the inherited server `importDOM()`.

## Fix

Two files. In `packages/richtext-lexical/src/features/horizontalRule/client/nodes/HorizontalRuleNode.tsx`:

- add `DOMConversionMap` to the lexical type import
- add a `static override importDOM()` on the client node returning an `hr`
  conversion that calls the file's already-present but unwired
  `$convertHorizontalRuleElement()` — the version that creates the client node

This matches the working sibling pattern in `RelationshipNode` and `UploadNode`,
which both override `importDOM()` in the client class with a conversion that
creates the client node. Plus `HorizontalRuleNode.spec.ts`: a headless editor
registers the client node and runs its `<hr>` DOM conversion.

## Verification

RED first on unmodified `3.x`: the new spec failed with the exact issue error —
`Create node: Type horizontalrule in node HorizontalRuleServerNode does not
match registered node HorizontalRuleNode with the same type` — proving the root
cause. GREEN after the fix: 1/1.

Gates on the exact committed tree (`PAYLOAD_DATABASE=sqlite`, no MongoDB):

- Focused `HorizontalRuleNode.spec.ts`: 1 passed.
- `pnpm test:unit`: 240 files passed / 1 skipped, 2602 tests passed / 4 skipped / 0 failed.
- `pnpm --filter @payloadcms/richtext-lexical build`: clean, 526 files compiled
  plus client bundle and declaration emit.
- `pnpm exec prettier --check` on both changed files: clean.
- `pnpm exec eslint` on both changed files: 0 errors (3 warnings — 2 pre-existing
  in the source file, 1 ignored-spec warning).

Non-visual change (editor paste behavior) — no before/after screenshots in the PR body.

## Claim check

Open, 0 comments, labels `plugin: richtext-lexical, v3`. Rechecked 2026-11-18
live before commit, before push, and before PR creation: still open, 0 comments,
no open PR references it. Title scope `richtext-lexical` confirmed on the
allowlist from recent merged PRs.

## Activity

- 2026-11-18 — Picked #16477 from the corrected unclaimed sweep. Root-caused the
  `<hr>` paste crash to the missing client `importDOM()` override via a RED spec
  that reproduced the issue's exact error, fixed it, shipped PR #19703.
