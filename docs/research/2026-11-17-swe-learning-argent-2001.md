# SWE-Learning — open-source delivery, the argent way (2026-11-17)

ELI19 walkthrough of what PR #2001 cost us, so next delivery is cheaper.
Not a substitute for LEARNING.md (one-liners) or JOURNAL.md (what happened) —
this is the "how to be a guest in someone else's repo" manual.

## The one idea that covers 80% of it

The unit test mocks the exact thing that broke. Local fast paths mask remote
failures. So: **reproduce the reporter's world before you say "fixed".**
A green suite here proved the code inside one process. The bug lived at a
machine boundary (client vs tool-server on different hosts), which only the
`argent link` path ever exercises. Next time the repro *is* the spec.

## What "delivering better" means on argent specifically

Argent is a native-boundary product: the artifact travels over a wire from a
tool-server to a client, with three different code paths for the same bytes.

1. **Co-located** — file exists at the handle's `hostPath`; the client reads
   it in place. Zero network. This is every Mac dev's everyday experience,
   and the path that hides the bug.
2. **Remote cache** — `hostPath` means nothing locally; the client downloads
   over `GET /artifacts/:id`. This was the broken path.
3. **Durable save** — `.argent/recordings` etc., size-checked, never GC'd.

The product *is* the seam. Testing path 1 and shipping it as "tested" is
how PR #2001 shipped a regression a reviewer found in minutes. The wire
`size` field meant "the folder's stat entry" (320 bytes), and the tar was
8.9 MB; only walking the whole path (register → HTTP → cap → extract)
showed it.

## The pre-push checklist (30 minutes, catches this class)

1. **Both hosts exercised?** Same-machine *and* cross-machine (Docker/container
   on this Mac counts). If you physically cannot, write the limitation in the
   PR body. "Verified" with a named gap beats "verified" with an unnamed one.
2. **All three paths?** Cache download, durable save, local in-place. One is
   almost never enough.
3. **Byte-level check for artifacts?** `diff -r` extracted vs source bundle.
   "File exists" is not evidence.
4. **Fresh build from the exact tree?** Stale `dist/` flips red/green both
   ways — we hit it twice (archive rebuild fixed 3 phantom failures).
   `rm -rf dist && tsc` before you trust *any* result.
5. **Environment before logic.** Dead VM, full disk, 99% volume — check the
   machine before the code. `limactl list` said "No instance found" while
   colima claimed Running; that lie cost an afternoon until suspected.
6. **Environment failure = named, not hidden.** If you can't run it, the PR
   says which part ran and which didn't. Maintainers forgive gaps; they do
   not forgive fiction.
7. **Read the producer of every wire field** before you constrain by it —
   `stat` on a directory returns the folder entry, not the content. Assume
   wire JSON is hostile until the source that emits it says what it means.
8. **The maintainer's angle.** They re-run your steps, today, with their
   Docker/simulator/CI approval rights. Make that a 5-minute job: push,
   then a short reply naming the exact command.
9. **Push before you reply. Bug first, apology never — receipts instead.**
   Inline on the review thread. Thanks, fix, evidence, path to re-check.
10. **Ask "how did the reviewer find this?" and re-walk it.** hubgan ran
    Docker + iOS simulator; the whole value of his review is that path.
    If you never walk it, the fix is a guess.

## The human part (what no LLM owns)

- Deciding a green suite proves nothing about *this* bug class.
- Doing the boring repro instead of the interesting investigation.
- Publishing — a human here signs off before anything leaves the machine.
- Saying "I didn't run X" out loud.
- Size of the PR, shape of the reply, when to stop.

The LLM-shaped part (fine to delegate): targeted search, RED/GREEN loop,
gate orchestration, distillation prose. Delegating *those* is freeing time
for the list above.

## The closing fact

"Not reproducing environments" is not a personal quirk to fix in yourself —
it's the ordinary failure mode of anyone with a fast loop and a green suite.
The discipline is choosing the slow boundary on purpose: once, deliberately,
before the reviewer does it for you.

## Finding what the reviewer finds — before they do

hubgan's review caught what CI and our 321-green suite could not. Four
moves, each under ten minutes, would have caught it at design time:

1. **Read the producer of every field you touch.** I constrained by the
   handle's `size` without opening `registry/src/artifacts.ts` — where
   `size = stat(hostPath).size` on a directory, a folder-entry number.
   Rule: before you constrain by a wire field, fff its name in the repo and
   read what actually computes it.
2. **Enumerate the hostile input, not the friendly fixture.** The PR existed
   to survive a compromised tool-server, yet never asked which legal wire
   shape breaks the new cap. A directory bundle is exactly that shape by
   construction. Rule: for each control, ask "what input can't I trust?"
   and shape the fix around it.
3. **Audit the fixture space.** Every archive test in the suite declared
   `size: 0` — zero coverage of non-zero archive sizes, visible in one
   grep. Rule: when adding a case, ask which dimension has exactly one
   value across all existing tests; that dimension is your coverage hole.
4. **Walk the path end-to-end with a fake remote before pushing.** A
   `hostPath` that doesn't exist locally, or a scratch container, costs five
   minutes and exercises the only path co-located dev setups hide.

The meta-skill is reviewer-think-first: spend minutes as the maintainer
whose job is finding what's wrong, across wire honesty, hostile input
shapes, and the reporter's repro — or ship it named as unverified.

## The loop, end to end (what a senior does without thinking)

Below is the full procedure from cold landing in a repo you haven't touched to
a merged PR, and where the verification ladder sits. It's the same shape for
argent, Paradev, Storybook, TypeGPU, open-design — only the gates change.

```mermaid
flowchart TD
    A[Land in repo — cold] --> B{Conventions doc /<br>clone skill fresh?}
    B -- no --> C[MINE: ~30 merged PRs,<br>review threads, gates,<br>CONTRIBUTING]
    C --> D[ENCODE: rewrite clone skill +<br>conventions doc, date it]
    B -- yes --> E
    D --> E[REPLACE: read the reporter's<br>issue / review comment verbatim]
    E --> F[RED: failing test or repro<br>before the fix]
    F --> G[GREEN: smallest diff, one concern]
    G --> H[VERIFY LADDER — bottom to top]
    H --> H1[L0 precautions: rules, .gitignore<br>junk, stale dist, wire producers]
    H1 --> H2[L1 targeted tests: RED then GREEN]
    H2 --> H3[L2 full package: tests, build,<br>types, lint, knip]
    H3 --> H4[L3 merged state: rebase onto<br>origin/main, re-run everything]
    H4 --> H5[L4 environment repro: container/<br>Docker, real artifact, diff -r]
    H5 --> H6[L5 repo comprehension: read the<br>producers at the seam, trace the data]
    H6 --> H7[L6 honest evidence: what you ran,<br>what you didn't]
    H7 --> I[Push → reply inline with SHA +<br>numbers + shortest re-check path]
    I --> J[Reviewer responds]
    J -- fixes requested --> E
    J -- merged --> K[JOURNAL + LEARNING +<br>skill refresh]
    K -. self-learning edge .-> D
```

### The two halves people skip

- **Landing (A–E).** The expensive question is never "how do I write this?"
  but "what does this repo already teach me about writing this?" — merged PRs
  are the answer key. Skipping this half is why AI-generated PRs die in
  review while a careful human lands the same fix in an afternoon.
- **The ladder (H).** Most failures live at rungs 2–5 (stale dist, wrong
  environment, half-reproduced boundaries) — never at rung 1. Verify bottom
  up and never claim a rung you didn't run.

### Why constraints make you faster

A constrained repo decides 90% of the taste questions before you start:
no new files, no new flags, one commit, body shape, gate list. Decisions
already made are speed. The truth is that your only degrees of freedom are the diff, and the diff is
where the reviewer looks — spend your freedom there and nowhere else.

### Edge cases to name every time

1. Co-located masking — same-machine tests never see the remote path.
2. Wire-field lies — a field's meaning lives with its producer.
3. Fixture monotony — every test with the same value of a dimension hides it.
4. Stale `dist/` — rebuild, never trust cached results.
5. Size ceilings — a cap that drops a legitimate case (>2 GiB traces) is a
   known bound, not a passing state; say it in the body.
6. Environment decay — dead VM, 99% full disk, corrupted colima: check the
   machine before the code, every time.
7. Process rot — draft PR, blocked branch protection, maintainer-only labels
   (`bug`, `qa:skip`), fork CI `action_required`: none of these are your
   fault, but all of them are yours to notice and report.

### The reviewer's feedback is the next iteration of the loop

Push → inline short reply (regression named, SHA, numbers, re-check path) →
fix in follow-up commit → re-push → reviewer re-fires (Looper-style reviews do
this automatically per push). Every CHANGES_REQUESTED is a training
example: extract the reflex into the per-clone skill, and the next PR in that
repo starts from it. That is the self-learning loop — a gate, not a daemon.

## Forensic autopsy — why this slipped past everything we knew

Question: wasn't it obvious from the data we already had? The answer, item by
item, from the 2026-11-16 state (before the PR was cut):

| Signal that existed | Where it lived | What it would have caught |
|---|---|---|
| `resolveLocalFile: "size/mtime are meaningless for a dir"` | `packages/argent-tools-client/src/artifacts.ts`, same file as the patch, ~100 lines above the edit | the cap applying a size semantic to directories |
| `register()`: `size = st.size` on any stat — including directories | `packages/registry/src/artifacts.ts:156` | field meaning diverges per artifact kind |
| archive selectors: sizes never apply to extracted bundles | same file (existing archive branch returns before the length check) | truncated-trace failure mode |
| All archive fixtures at `size: 0` | `test/artifacts.test.ts` by inspection — 1 grep | fixture-monotony coverage hole |
| The repo was mid-change: `#1299` (zstd negotiation) landed on `origin/main` between our base `a047edbb2` and today's `origin/main` | git log origin/main | API drift under an unrebased branch |
| Conventions mining did not exist; first contact with argent was from the issue alone | repo conventions/skill absence | enforceability of all of the above |

The data was never missing — the integration was. Every fact sat inside the
repo, one file, one grep. What was absent is what the playbook now mandates:
a deliberate pre-contribution sweep that connects facts at decision time.
Human review emerged not because the reviewer is cleverer, but because he
carries the operational semantics agents lack: what a Docker/Linux tool-server
actually streams over `/artifacts/:id` on a real machine — the one place wire
truth lives. Preventing review-findable defects is not about reading more;
it is about the five gates now in the ladder (producer check, hostile-fixture
audit, merged-state, boundary repro, re-mine) fired before the reviewer does.

Prevention in one line: a wire field used to enforce anything must refuse an
input kind it was not defined for — directories taught us this by dropping a
trace that existed all along in the docs one screen away.

Deeper forensic pass (2026-11-17): see `2026-11-17-argent-2001-shadow-review.md` —
per-signal reasons, the shadow mine (what argent's PRs would have taught and
what they never could), and the three-legged verification protocol now binding
on argent-class diffs.
