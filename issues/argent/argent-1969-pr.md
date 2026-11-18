# PR #2001 — Argent #1969

- Status: PUBLISHED 2026-11-16, open, MERGEABLE.
- PR: https://github.com/software-mansion/argent/pull/2001
- Issue: https://github.com/software-mansion/argent/issues/1969 — body opens with `Fixes #1969`.
- Base `main` ← head `stussysenik:fix/cache-artifact-size-cap`.
- Single commit `4469c6c fix(tools-client): cap artifact download` in
  `~/Desktop/argent`. Two files, +57/-7.
- Maintainer edits enabled. Issue #1969 cross-reference confirmed on the issue
  timeline.

## Body posted

```md
Fixes #1969

## Summary

Cache-path artifact downloads now read through the same bounded reader as
durable downloads. A handle's declared `size` caps the body when usable;
directory bundles, which announce `size: 0`, get a hard 2 GiB ceiling. The
existing byte-count integrity check is unchanged.

## Why

`materializeArtifacts` used `Buffer.from(await res.arrayBuffer())` on the
temp-cache path, before any size check. A compromised tool-server could answer
with a body of any size and the long-lived MCP or CLI process held all of it in
memory. The reporter's repro — a 300 MB body for a handle announcing 1234 bytes
— grew `arrayBuffers` by 456 MB before the call returned null.

The reader cancels the response stream once it passes the cap, so an
under-declared body is abandoned instead of buffered. A size-unknown directory
bundle still downloads and extracts: it uses the hard ceiling instead of a
zero-byte cap.

## Testing

- RED first: a regression test streams 200,000 bytes for a handle declaring 8;
  on unmodified source the body is fully read (`cancelled === false`), after
  the fix it is cancelled after the first chunk. The test asserts cancellation
  and that fewer than all chunks were pulled.
- Reporter-style repro on the built package: a 300 MB body for `size: 1234` now
  streams 2 MB and grows `arrayBuffers` by 2 MB.
- `npm test -w @argent/tools-client`: 21 files, 321 passed, 1 skipped.
- `npm run build`, `npm run knip`, `npm run typecheck:tests -w
  @argent/tools-client`, `npm run lint`: all pass. Lint needs
  `NODE_OPTIONS=--max-old-space-size=8192` on this machine; the default 4 GB
  heap OOMs before reporting.

## Risks

A cache-path artifact whose real body is larger than its declared size was
already rejected by the integrity check; it is now rejected earlier and with
bounded memory. A single-file download above 2 GiB is refused, matching the
durable path. No public API or wire contract changes.

AI assistance: Claude (via OpenCode) wrote the fix and regression test; the
gate results above are from commands run on this branch.
```

The owner may amend the body; this draft was posted because the directive to
"create and fully lead" a PR was treated as publishing authorization, following
the recorded precedent for Storybook PR #37487.

## Follow-up loop

- Push any review fix to `fix/cache-artifact-size-cap` on fork `stussysenik/argent`;
  the PR tracks that branch.
- Do not reply to reviewers or post issue comments without a fresh owner yes.
- Argents issues close on merge via `Fixes #1969`; no separate issue action.
- No CLA or PR template found in the repo's `.github/` or `CONTRIBUTING.md`.

## Re-check 2026-11-17

- **Merge blocker:** live API reports `isDraft: true` and
  `mergeStateStatus: BLOCKED`. This record's "not a draft" claim was wrong from
  publication. A draft cannot merge; someone with write access must mark it
  ready for review. GitHub-side checks show only CodeRabbit `skipped` and a
  `pending` combined status — the six fork workflows are still `action_required`
  (maintainer approval). Zero reviews, zero comments, no requested reviewer.
- Gates re-run on this exact branch after a branch-correct rebuild: targeted
  52/52, package 321 pass + 1 skip, build/knip/typecheck:tests/lint all exit 0.
  RED re-proved on current tree by reverting only the source file: `expected
  false to be true` at the `cancelled` assertion. Source restored; tree clean.
- The branch predates upstream #1299, which touched both target files.
  `git merge-tree --write-tree origin/main fix/cache-artifact-size-cap` reports
  no conflict, and the lines this fix changes (`MAX_DURABLE_BYTES`, the cache
  `arrayBuffer()` read) are unchanged on current `main`. No rebase needed for
  correctness; a rebase would only make CI exercise the exact merged tree.

## Proposed body restructure (2026-11-17, not posted)

Merged-outsider pattern (`## Summary` / `## Why` / `## Testing` with numbers /
disclosure) applied; knip claim corrected to the unbuilt tree CONTRIBUTING
requires; freshness line added. Posting needs a fresh owner yes.

```md
Fixes #1969

## Summary

Cache-path artifact downloads now read through the same bounded reader as
durable downloads. A handle's declared `size` caps the body; directory
bundles, which announce `size: 0`, get a hard 2 GiB ceiling. The byte-count
integrity check below the reader is unchanged.

## Why

`materializeArtifacts` used `Buffer.from(await res.arrayBuffer())` on the
temp-cache path, before any size check. A compromised tool-server could answer
with a body of any size and the long-lived MCP or CLI process held all of it
in memory. The reporter's 300 MB repro grew `arrayBuffers` by 456 MB before the
call returned null.

The reader cancels the stream once it passes the cap, so an under-declared
body is abandoned instead of buffered. A size-unknown directory bundle still
downloads and extracts through the hard ceiling.

## Testing

- RED first: a regression test streams 200,000 bytes for a handle declaring 8;
  on unmodified source the body is fully read (`cancelled === false`); with the
  fix the stream is cancelled before all chunks are pulled.
- Reporter-style repro on the built package: a 300 MB body for `size: 1234`
  streams 2 MB and grows `arrayBuffers` by 2 MB (was 300 MB / 456 MB).
- `npm test -w @argent/tools-client`: 21 files, 321 passed, 1 skipped.
- `npm run build`; `npx tsc --build --clean && npm run knip` (unbuilt tree per
  CONTRIBUTING): clean; `npm run typecheck:tests -w @argent/tools-client` and
  `npm run lint`: pass. 8 GB lint heap.
- Verified on the exact pushed tree 2026-11-17; this branch merges cleanly with
  upstream #1299 (`git merge-tree`, no conflict).

## Risks

A cache-path artifact whose real body is larger than its declared size was
already rejected by the integrity check; it is now rejected earlier and with
bounded memory. A single-file download above 2 GiB is refused, matching the
durable path. No public API or wire contract changes.

AI assistance: Claude (via OpenCode) wrote the fix and regression test; the
gate results above are from commands run on this branch.
```

## Live status 2026-11-18

- 2026-11-18 — PR #2001 head moved to `df9b249` (`fix(tools-client): skip
  declared size`), pushed 2026-11-17T12:42Z; OPEN, non-draft,
  `BLOCKED`/`CHANGES_REQUESTED` (hubgan's review predates the commit).
  Awaiting maintainer re-review; no reply without owner yes.
