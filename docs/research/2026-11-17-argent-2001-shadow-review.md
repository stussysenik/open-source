# The shadow review of argent #2001 — the PR hubgan shouldn't have needed

Retrospective, written 2026-11-17 after the mine completes. Purpose: answer
"what knowledge was missing, where did it live, and which PRs would have
taught it?" — and to split the prevention problem into three legs, because
pulling the wrong one produces exactly this kind of miss.

Companion docs: `2026-11-17-swe-learning-argent-2001.md` (the autopsy table)
and `../case-autopsies.md` (the cross-repo cases). This file is the argent
deep-dive; it repeats nothing already tabulated.

## 1. The verdict in one line

hubgan found in minutes what three verification layers missed — because all
three were approximations of his repro, never his repro.

## 2. Reconstruction of the arc (as recorded in JOURNAL.md)

1. Issue #1969 framed the problem as: cache-artifact reads can exceed the
   declared cap; the 300 MB repro streams more than expected.
2. Branch `fix/cache-artifact-size-cap` cut from `main` `a047edbb2` (behind
   `origin/main` — #1299 already merged upstream).
3. `readCapped` semantics reused; a test written for the single-file path and
   a bundle fixture with `size: 0`; all gates green (52/52 targeted;
   321 pass + 1 skip).
4. PR #2001 opened with a cross-reference. Fork CI sat at `action_required`
   (first-time contributor). Mac-local artifact paths resolved from the same
   machine — co-located masking, untested.
5. 2026-11-17T10:29 — hubgan CHANGES_REQUESTED: the server reports the
   *folder's* stat size; client truncates the download; `.trace` silently
   dropped over `argent link`.

No step was sloppy as executed; every step was scoped wrong as understood.
The issue framed *unbounded read*; the fix answered *bounded read*; the
review needed *wire-truth reproduction*. Same patch shape, wrong question.

## 3. The knowledge that existed, and the specific reason it failed to load

| # | Signal | Where it lived | Why it never reached the diff |
|---|---|---|---|
| 1 | `size/mtime are meaningless for a dir` | same client file, `resolveLocalFile` doc comment ~100 lines above the edit | Not in the call path under edit; author never re-read the file's header once the failing read looked actionable |
| 2 | `size = st.size` on the stat entry of a directory | `packages/registry/src/artifacts.ts:156` | Author never opened `packages/registry` — the diff crossed a package boundary with no producer read |
| 3 | archive branch returns before the length check | `packages/argent-tools-client/src/artifacts.ts` | "Archives already handle it" — the bundle analog never got asked |
| 4 | every archive fixture declares `size: 0` | `test/artifacts.test.ts` | Green tests were read as coverage; pass ≠ coverage |
| 5 | base `a047edbb2` behind `origin/main` (#1299 merged 11-16) | git | Stale-base trap — already-recorded lesson; gates were stale-aware but reasoning wasn't |
| 6 | fork first-push at `action_required` | GitHub | Assumed merge-block, moved on; nobody re-ran the *cross-machine* path while waiting |

Note for the honest ledger: **no closed or merged argent PR contains fact #2.**
It is emergent behavior of `register()`, visible only by reading the source.
PR history cannot teach runtime facts — this boundary is load-bearing; see §6.

## 4. The shadow mine — what argent's closed/merged PRs WOULD have taught

Hypothetical: the 30 merged + the closed-unmerged landscape had been read
before cutting the branch. Each finding → the behavior it would have induced:

- **hubgan's #783 inline** (Pixel 7 emulator, API 34: 1024 B `application/octet-stream`
  → main reports 1024 B, the branch's logic 2048 B; the log prints `Fetch 500 MB`
  for zero bytes moved; HEAD/304 reported cached Content-Length as body; same
  gzipped response measured 107 B on Android vs 40025 B on iOS).
  *Induced behavior:* this reviewer demands measurement, not reasoning.
  → we cut the PR with a proxy test and zero bytes measured. **This single PR
  would have told us to bring a wire measurement to the PR.**
- **#843 (filip131311)** — `launchArgs` silently dropped when the app is
  already running; merged after personal hardware runs (argv observed:
  `Preferences -AppleLanguages (fr)`); maintainer pushed 2 commits onto the
  contributor's branch.
  *Induced behavior:* native/platform paths require the device or the simulator,
  or they don't merge. → we were building a download-path fix for a native
  tool without running one link. The 300 MB disk fixture was a stand-in, and
  we knew it.
- **#1439 (latekvo)** — regression on RN ≤0.72 / Vega VVD from a flag that
  was "almost added to `0.76` but was dropped shortly before release."
  *Induced behavior:* verify release reality, not docs. → we verified our
  *test* reality (fixture declared size 0), never the wire's.
- **#954 (kasperski95)** — deletion broke cross-references; latekvo demanded
  a sweep; #954 merged only after the sweep.
  *Induced behavior:* diffs that invalidate X must carry the grep that proves
  it. → we never enumerated the callers of `readCapped`.
- **#1638 (thisisshivamtiwari)** — small, correct fix, pFornagiel NIT then
  APPROVED; merges fast when obviously correct.
  *Induced behavior:* the fast lane exists, but it demands obvious correctness
  — "it was green" is not obvious correctness to hubgan; the bundle case was
  not obviously correct anywhere we looked.
- **#889 / #1050 / #1211** — docs PRs merging with zero human review.
  *Induced behavior:* attention concentrates on code; docs get a pass code
  never gets. → our fix was code-class (tooling), the highest-scrutiny lane;
  we ran the docs-lane verification budget on it.
- **kasperski95 "Out of scope of this MR" ×2, both accepted.**
  *Induced behavior:* scope discipline is accepted, not penalized. → nothing
  about the bundle case excused our omission of it; it was in-scope by any
  honest reading of the issue.
- **Closed-unmerged landscape** — nothing instructive for this fix:
  #1862 (docs moved repos), dependabot churn. (The substantive closed-
  unmerged lessons — xxiaoxiong's #9504 (same failure class as #2001:
  contract break + red workspace) — belong to open-design; see
  `../case-autopsies.md` C/B20. The point stands across repos: the nearest
  analogue to #2001 lived one door down in another tracker and we had never
  read it either.)

Counterfactual, stated honestly: even with all of the above, the 8.9 MB
tar's real size would still have been unknown until measured. The shadow mine
teaches **posture**; only the producer read and the boundary repro teach
**fact** and **truth**. See §6 — asking the mine for #2001's answer would
have been a category error.

## 5. The three-legged verification protocol (now binding)

Every diff, before it leaves this machine:

- **Leg A — Posture.** Mine the repo's 30 latest merged + recently closed
  community PRs; classify the gate (measurement-first / CI-first /
  process-replaced / single-taste / batched-QA); read 5–10 review threads
  verbatim. *Tells you how this reviewer reviews.* Output: one sentence in
  the PR body — "Review culture here: <class>; this PR brings: <evidence>."
- **Leg B — Fact.** For every field, cap, flag, or branch your diff
  constrains: read its producer (`size = st.size`), enumerate its callers,
  state the invariant your diff must preserve. *Tells you what your code is
  actually touching.* Output: one sentence — "Producer: <what it computes>;
  callers enumerated; invariant held: <statement>."
- **Leg C — Truth.** Run the boundary the reporter exercised: container /
  cross-machine / real artifact; byte-compare or named-unverified. *Tells
  you whether it works.* Output: "Wire repro: <what ran, bytes compared>"
  or an explicit "unverified" line.

#2001 ran: A (none), B (none), C (none — the Docker repro came after review).
Green gates ran instead of all three. That asymmetry is the whole miss.

## 6. The epistemic boundary — why no amount of mining substitutes

1. **PR history carries decisions and norms, never runtime facts.** The
   mine can tell you hubgan measures bytes before he reads code; it cannot
   tell you the wire reports a folder's stat size.
2. **Posture defects are mine-catchable; logic defects are producer-catchable;
   reality defects are boundary-catchable.** Each leg exists because the
   other two cannot fake it. Skipping Leg B and asking Leg A is how #2001
   happened twice in one PR.
3. **Closed PRs are the highest-information items in the mine** — the
   rejection text is free training from the reviewer's chair. Our argent
   closed set was empty of instructive cases; open-design's was not —
   we read it only after writing this file. The mine was three days late
   exactly like the repro.
4. **The mine's limits are the mine.** Maintainers in five repos have never
   written "read `register()` before capping the download" anywhere — because
   no PR was the place for that sentence. Some knowledge lives only in source,
   some only in hardware, some only in the reviewer's head. The protocol
   exists so that ignorance of any one of the three cannot reach a push.

## 7. The missing-knowledge inventory (exact)

1. `register()` sets `size` from `stat(dir).size` for directories (fact;
   in-repo; never read).
2. `resolveLocalFile` already encodes "size/mtime meaningless for a dir"
   (invariant; same file; never re-read in context).
3. hubgan's repro path is `argent link` across machines (his re-check path;
   never exercised).
4. This machine's Docker/Colima/disk decay had already bitten three times in
   this repo (stale dist, dead VM, full disk) — and the fix still shipped on
   local gates (environment-reality fact; known; weighted wrong).
5. argent had no closed-PR lessons, which should have increased—not
   decreased—the repro duty; absence of precedent is not absence of need.
6. Cross-PR: the identical failure class (contract break + red workspace)
   was sitting in open-design #9504, closed unmerged the same week. Both
   unread at decision time.

## 8. Protocol changes encoded (pointer, not duplication)

- Playbook §2 now mandates verbatim review-thread reading before numbers.
- Playbook §8 companion: `docs/reviewer-think-first.md` (per-repo budgets,
  preventable-case lists, pre-review checklists).
- Playbook §5 L4/L5 (boundary repro + repo comprehension) are Leg C/Leg B.
- This file is Leg-A/B-directive: the next argent-class wire diff without a
  Leg B sentence and a Leg C line does not get pushed — by process, not by
  taste.
