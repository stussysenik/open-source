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
