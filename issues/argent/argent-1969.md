# Argent #1969 → PR #2001 — Cache-path artifact buffers the whole response before any size check

- Issue: https://github.com/software-mansion/argent/issues/1969
- State at selection: open, `bug`, `b:minor`, filed by Diplomat / Opus 5.5
- Checked 2026-11-16: no open PR, no cross-referenced PR, no assignee.
- Published 2026-11-16 as PR https://github.com/software-mansion/argent/pull/2001.

## Why this target

Chosen over #1968 (abort during extraction) and #1970 (EMFILE stdio) on merge
probability and value:

- One source file and one test file; the fix reuses the repo's existing
  `readCapped` helper instead of adding a pattern.
- Aligns with an already-merged defensive change in the same function (the
  durable branch), so the maintainers have shown they want exactly this guard.
- Memory-exhaustion impact from a compromised tool-server, with a measured
  repro (300 MB body for `size: 1234` grew `arrayBuffers` by 456 MB).
- #1968 needs a signal threaded through `safeExtractTarGz` (wider surface).
  #1970 needs four separate spawn sites changed.

## Problem

`materializeArtifacts` (`packages/argent-tools-client/src/artifacts.ts:519`)
read the temp-cache download with `Buffer.from(await res.arrayBuffer())` before
any size check. The durable branch above it already uses `readCapped`, which
checks `Content-Length` and each chunk against a cap.

## Fix shape (one source file + one test file)

- Source: cap the cache-path read at the declared size when it is a positive
  integer, else at a hard 2 GiB ceiling (directory bundles announce `size: 0`).
  Use `readCapped`, cancel on overflow, return null. The existing
  `value.size > 0 && data.length !== value.size` integrity check stays, so no
  handle that was previously accepted is now accepted with different bytes.
- Rename `MAX_DURABLE_BYTES` to `MAX_ARTIFACT_BYTES` and widen its doc: the
  ceiling now covers both download paths.
- Test: `packages/argent-tools-client/test/artifacts.test.ts`, in the main
  `materializeArtifacts` describe. A real `Response` body streams 100 × 2000
  bytes for a handle declaring 8. Asserts the result is null, the stream was
  cancelled, and fewer than all chunks were pulled. State assertions, no
  timing or `/dev/fd` counts.

## Gates (all run on commit 4469c6c)

- RED: new test failed with `cancelled === false` on unmodified source.
- GREEN: 52/52 in `artifacts.test.ts`; package 21 files, 321 passed + 1 skipped.
- `npm run build`, `npm run knip`, `npm run typecheck:tests -w
  @argent/tools-client`, full `npm run lint` with
  `NODE_OPTIONS=--max-old-space-size=8192`: all exit 0. The default 4 GB heap
  OOMs on this machine — environmental, not from the diff.
- Reporter-style repro on built dist: 300 MB body for `size: 1234` streamed
  2 MB and grew `arrayBuffers` by 2 MB, versus 300 MB / 456 MB reported.

## Publishing check at 2026-11-16

- Fork `stussysenik/argent` did not exist; created for this PR.
- Branch `fix/cache-artifact-size-cap` pushed at `4469c6c`.
- PR #2001 open against `main`, MERGEABLE, `maintainerCanModify: true`.
- Issue timeline cross-references PR #2001. Contributors cannot close issues;
  #1969 closes when the PR merges with `Fixes #1969`.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 5 — Review (PR #2001; hubgan CHANGES_REQUESTED 2026-11-17; fix re-verified green on the rebased head 2026-11-17, archive-dist rebuild).

## Learning (ELI19)

- 2026-11-17 — **Declared size**: the single number the server says an artifact is "worth." For a normal file it equals the file. For a *folder* it's the folder's own `stat` entry (~a few hundred bytes) — it says nothing about how big the tarball inside is (megabytes). #2001 shipped trusting it; the fix was refusing to.
- 2026-11-17 — **Tar-body vs the folder**: the thing that actually travels over HTTP is a `.tar.gz` whose filename hides a whole directory (`session.trace/…`). A download cut at "folder size" is silently truncated mid-stream and the artifact vanishes with zero error.
- 2026-11-17 — **Wire path vs co-located**: same machine = the client opens the folder directly, no download, bug invisible. Different machines (`argent link`, e.g. tool-server in a container) = everything crosses HTTP, where the bug bites. "Works on my machine" proved nothing.
- 2026-11-17 — **Synthetic trace**: a made-up stand-in bundle (a tar we built ourselves) used when the real one can't be produced (Linux can't drive an iOS simulator to make an actual `.trace`). It proves the plumbing, not the real-world path — say it out loud in the review.
- 2026-11-17 — **Docker/loopback wire repro**: server and client on one box over real HTTP sockets; the byte-compare of the extracted output is the evidence, not "no error printed."
- 2026-11-17 — **Producer check (Leg B)**: before capping any wire field, read the code that *creates* the value (`register()` setting `size = stat(dir).size`). The field's meaning lives in the producer, nowhere else.
- 2026-11-17 — **Resolve conversation vs approving review**: "Resolve conversation" ticks the inline thread done; argent's main needs **1 approving review**, not thread resolution. The reviewer owns the close; authors don't pre-resolve.
- 2026-11-17 — **CHANGES_REQUESTED is data, not verdict**: it's the reviewer's measurement ("traceFile is null over the link"), best taken as the repro spec. Fixing to satisfy the re-run beats arguing past it.
- 2026-11-17 — **action_required**: GitHub's first-time-contributor fork-CI gate — fork workflows sit unrun until a maintainer clicks approve once; expected, not a signal about the code.
- 2026-11-17 — **The three legs (posture / fact / truth)**: posture = how this reviewer reviews; fact = what your code actually reads; truth = does it work on the real path. #2001 skipped all three; local gates are never a substitute for the third.
- 2026-11-17 — **The ticket in one line**: the cache-download read unknown bytes into memory; the fix capped it — the cap was right in principle, wrong in what it trusted.
- 2026-11-17 — **The trap**: the server's "declared size" is true for files but a fiction for folders shipped as tarballs — we believed the folder's sticker (~256 B) instead of the package inside it (megabytes).
- 2026-11-17 — **Why local was green and the wire broke**: same machine = the client opens the folder directly, nothing downloads; only cross-machine (`argent link`) crosses HTTP where the cap fires — environment is part of the test.
- 2026-11-17 — **Why a synthetic Docker check isn't the verdict**: Linux can't run an iOS simulator to make a real `.trace`; the bytes we compared were our own fixture's — hubgan's repro is the only authority.
- 2026-11-17 — **What the review actually was**: not an opinion, a measurement — "traceFile is null over the link" is a repro spec with a stop condition, address it like one.
- 2026-11-17 — **What "fixed" means here**: archives ignore the declared size and ride a 2 GiB ceiling; single files keep their declared-size cap; regression test = `size: 256` handle vs 64 KB payload.
- 2026-11-17 — **Force-push**: rewriting our fork branch after the rebase rewrote commit SHAs — safe on our own fork (never main), always owner-gated.
- 2026-11-17 — **What finishes this**: hubgan re-runs his repro and approves; the Resolve button is decorative, the approving review is the merge gate (argent main: 1 approval required, thread resolution not required).
- 2026-11-17 — **The bug in one picture**: the tool-server mails you a crate; the slip on the crate says 256 B, the books inside weigh megabytes — we trusted the slip, cut the delivery short, and the app never said anything was missing.
- 2026-11-17 — **No error ≠ no bug**: the dangerous failure here was silence — a truncated bundle still "downloaded," and the client just reported `traceFile: null` with no warning anywhere.
- 2026-11-17 — **One folder, one tar, one lie**: directories travel as a single tarball; the stat size describes the folder itself, never the tar of its contents.
- 2026-11-17 — **The reviewer is the final exam**: our green tests prove the plumbing with invented data; only his machine (iPhone + simulator) can certify a real `.trace` arrives — his repro is the passing grade.
- 2026-11-17 — **Your one action**: the owner pushes the branch, then picks the reply to hubgan; the merge gate is one approving review — the Resolve button is decoration.

## Live status 2026-11-18

- 2026-11-18 — `gh pr view 2001`: OPEN, not draft, head
  `df9b24904d0ed293735746a4943d44093cc39a3a` (`fix(tools-client): skip declared
  size`, senik 2026-11-17T12:42Z). The hubgan regression fix is pushed to our
  fork, not local/uncommitted. `mergeStateStatus: BLOCKED`,
  `reviewDecision: CHANGES_REQUESTED`; hubgan's review (2026-11-17T10:29Z)
  predates the commit — awaiting his re-review. No reply without a fresh owner yes.
