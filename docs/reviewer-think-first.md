# Reviewer-think-first — per tracked repo

The doctrine in one line: a maintainer's attention is the scarcest resource in
open-source, and every PR is a request against it. We help always by spending
our time before theirs — arrive with the review already half-done, and never
hand them a cost we could have absorbed.

Built from the 2026-11-17 merged-PR mines (`docs/research/*-raw.md`), our own
PR arc (`issues/`), and the #2001 autopsy
(`docs/research/2026-11-17-swe-learning-argent-2001.md`). Numbers navigate;
this file is the understanding. Where evidence is thin, it says "not mined" —
do not extrapolate.

## How to read each section

1. **The budget** — who pays, for what, and what they check first.
2. **What reached them that was preventable** — real cases from the mines and
   from our arc, with the check that would have caught it.
3. **The pre-review checklist** — what we must run *before* asking for review.
4. **How we help** — the shape our reply takes when they respond.

---

## software-mansion/argent — budget: hardware truth, measured

**The budget.** hubgan (9/30 recent merges), latekvo (6), filip131311 (6).
First act is a repro on real hardware or a realistic boundary — Pixel 7/iPhone
17 Pro byte counts, Vega VVD eval repro, argv dumps. Empty-body approvals are
normal for small, obviously-correct fixes. Native PRs may wait weeks, but
correct ones do not get rejected — attention goes where claims are cheap to
check. Docs PRs merge with no human eyeball; accuracy nits that could mislead
an agent still block.

**Preventable, reached review:**
- *#2001 (ours)*: client capped a download using a wire field whose producer
  said something else (folder stat 320 B vs 8.9 MB tar body). Preventable
  check: read the producer of every wire field you constrain on. Not
  preventable by any local test — only by the cross-machine boundary or by
  reading `register()` + `resolveLocalFile` (the answer was already in the
  file we were editing).
- *#783 (mjq2020)*: size semantics fought wrong for 19.6 days. Byte counts
  device-measured first, review came second. Preventable check: measure
  before coding anything touching network bytes.
- *Docs inconsistency after edits* (#954, latekvo): cross-reference sweep
  required after deletion. Preventable check: `grep` every reference your
  diff invalidates.

**Pre-review checklist.**
1. Producer check: for every wire field in the diff, read the producer.
2. Cross-machine/boundary repro or it ships labeled unverified — never
   green-claimed.
3. Hardware/simulator evidence for anything native (argv, byte counts).
4. Docs in the same commit (`packages/docs/`) or a "no docs needed" line.
5. `tsc --build --clean && npm run knip` on the unbuilt tree;
   `NODE_OPTIONS=--max-old-space-size=8192 npm run lint`.
6. Reply shape: push commits first, then one short inline — regression named,
   SHA, numbers, shortest re-check path. Never force-push after review starts.

**How we help.** Bring the measurement, not the argument. hubgan never re-runs
his repro twice — he expects your change to make his first run pass, or to
tell him exactly which of his steps now differ.

---

## ParadevAI/Paradev — budget: CI is the review; humans are the exception

**The budget.** ~2,500 merges in 120 days; 23/30 community PRs merged with
zero human review. saddlepaddle starts reviews from CI failures; Kitenite
approves after independently watching tests fail/pass. CLA Assistant gates;
humans (6/30, all maintainers) engage only when CI or scope says so. Median
13.2h turnaround; size is no blocker; zero labels exist.

**Preventable, reached review:**
- *CLA failures* (9169, 9502, 9503 merged anyway — but we don't gamble):
  preventable by the sign-once comment on the first PR:
  `I have read the CLA Document and I hereby sign the CLA`.
- *CI red at review request* — saddlepaddle's first line is CI; asking with
  red CI spends his first ten seconds on your negligence.
- *Scope creep* (#9651 → "should be an API fix, not a CLI fallback"):
  preventable by splitting at the seam before opening — API fix in PR A,
  CLI fallback in PR B.

**Pre-review checklist.**
1. CLA signed (first PR per account; every commit author covered).
2. `bun run lint:fix && bun run typecheck && bun run test` green — including
   snapshot guards (`resolveGithubRepo` over allowlists; fix before review).
3. Screenshots/before-after images for UI; they measurably speed review.
4. One concern, one PR; split stacked when scope demands (#9651 → #9699).
5. "Fixes #n" (auto-close) not "Fix for #n"; reply with `Addressed in <sha>`
   and per-bot file:line lists; reasoned pushback is fine if short and
   data-backed (#9439, #8102).
6. "Allow edits from maintainers" on.

**How we help.** Bring green CI and an auto-closable issue link; make the
bot's job mechanical and the human's job zero. If scope is the argument,
stack the PRs before anyone has to say so.

---

## software-mansion/TypeGPU — budget: one maintainer's taste, minute-by-minute

**The budget.** iwoplaza decides architecture with single-line rulings
("We want to throw in this case" — #3251, 2026-11-05), occasionally overrides
another maintainer's blocking review (cieplypolar on #3168 never re-approved;
merged anyway), and mostly merges with lightweight approvals. Bots review in
minutes forever, never gate. 26/27 needed a human APPROVED; #3265 didn't.
Long tail = attention scheduling. Median 3d.

**Preventable, reached review:**
- *Self-close after 8 days of bot-only review* (#3323, our fix's predecessor):
  the failure mode that killed the correct attempt. Preventable check:
  NEVER self-close; wait for a human — bots are not authority here.
- *Re-litigating a decided question*: a PR converting arrays when the
  maintainer ruled throw is dead on arrival regardless of test quality
  (#3302). Preventable check: read the issue thread *and* the maintainer's
  latest word before writing code; build the ruling, don't lobby it.
- *Post-approval CI red* — nothing in this repo stops a red train post-review;
  re-run and watch CI before calling it ready (cross-repo lesson from
  storybook, applies here too).

**Pre-review checklist.**
1. The maintainer's decision is quoted in your body (iwoplaza's #3251 comment).
2. `pnpm vitest run --project='!browser' packages/typegpu` +
   `pnpm --filter typegpu run test:types` + `pnpm test:style` +
   `pnpm test:circular-deps`, in that order, with counts.
3. Title `fix: <Capitalized summary>`, `Fixes #n` in body (not title).
4. Root-cause-first body with red-first proof and the failing assertion named.
5. Explicit reviewer ask (`iwoplaza`); never self-close; allow maintainer
   edits; add the #3252-style AI line.

**How we help.** Make his decision cheap to bless: cite his ruling, show the
red test dying on main, show it green on your head, and get out of the way.
He has 58 org peers and one attention budget.

---

## storybookjs/storybook — budget: judgment replaced by process

**The budget.** valentinpalkovic (22/30) and ndelangen (5/30) are the
reviewers; shilman/yannbf/brendonco don't review externals. Danger lints the
process (title, manual-testing section, labels we cannot set); the
storybook-contribution-review bot runs three stages (Architecture → code
quality → Runtime verification) and can flip APPROVED→CHANGES_REQUESTED when
CI goes red (#36754). Merge commits always. `review:verified` on 28/30 is
maintainer-applied. Median 66h for small CLI fixes (2–39h fast cohort).

**Preventable, reached review:**
- *Danger red at open* (qa label missing ×4, manual testing ×3): partially
  author-preventable (body headings, title format) and partially not
  (labels are maintainer-applied) — the correct move is to ask in-thread once
  for `bug` + `qa:skip|needed` (#37044 verbatim pattern).
- *CI red post-approval flip*: preventable by not declaring victory at
  APPROVED; watch the full pipeline (incl. `typescript-validation`) before
  the "ready" claim.
- *Body without `#### Manual testing`*: hard Danger fail; preventable by
  filling it with the actual manual run, or saying explicitly none was run.
- *Type-round-trip bots* caught mechanical issues maintainer-review would
  have bounced later (credit: the bot pre-paid the reviewer's cheap findings).

**Pre-review checklist.**
1. Title `Area: Capitalized summary` matching `^[A-Z].+:\s[A-Z].+$`.
2. First line `Closes #NNNN`; the repo template order; `### Testing` +
   `#### Manual testing` filled with real output or honest "not run" line.
3. Additive commits only — never force-push mid-review.
4. Ask in-thread for `bug` + `qa:needed|skip` with the one-line reason.
5. Expect the three-stage bot; treat each push as a fresh review cycle;
   reply to findings with commit-trace lines ("Fixed in `<sha>`").
6. Wait for maintainer CI approval on forks (`action_required` on this repo
   too, one-time per contributor).

**How we help.** The process IS the review here; our job is to satisfy the
process so a human cycles in at the end: correct title, manual-testing
section, labels asked once, CI green when they look, no surprises.

---

## nexu-io/open-design — budget: batched QA after deep review

**The budget.** lefarcen triages in minutes; Looper-stamped pool reviewers
(nettee, PerishCode, mrcfps — human-driven agent runners, unverified)
re-verify premises by construction (esbuild repro, file-line walks, local
test re-runs). ~One blocking edge per PR is the adversarial budget; four
blocking rounds in 30 PRs, all merged after same-hour fixes. The bottleneck
is **manual QA**, not review: approval ≠ merge; merges happen in batches
("merge parties"). Median ~18d. Docs/test/i18n diffs take the
`skip-validation` fast lane.

**Preventable, reached review:**
- *Blocking edge #1 on nearly every PR* (e.g. #8006 malformed-Bearer
  fail-open; #7586 blocking I/O on the async path; #7777 catalog duplicates):
  all are "the diff violates its own stated invariant." Preventable by
  stating the invariant the diff must preserve — in the body — and checking
  it mechanically before requesting review.
- *Empty template sections*: earn "please fill in" in minutes (#8283, #8397).
  Every section is mandatory — including the red→green Bug-fix verification.
- *Competing fixes flagged by lefarcen* (#7619 vs #7672): preventable by
  cross-checking open PRs against your area before opening, and merging the
  competing fix locally to prove coexistence (#9106).
- *Chasing merge time*: ignored by design; re-run requests and precise
  failure triage are rewarded; politeness about the queue is not.

**Pre-review checklist.**
1. Every template section filled; `Fixes #` only for issues you truly close.
2. Red on main → green on branch named with counts; `pnpm guard` +
   `pnpm typecheck` + package tests.
3. The data path visible in the PR (route → handler → normalizer), not just
   the happy-path diff.
4. Competing-fix sweep done; `git merge-tree` or equivalent noted.
5. No blocking-I/O-on-async-path, no fail-open defaults, invariant restated.
6. Pre-write the QA script for the validator ("here is what to exercise").
7. Expect one blocking edge; answer with repro + fix SHA, <1h if possible.

**How we help.** Make QA impossible to skip: red→green, exact steps, counts,
a pre-written QA script. The reviewer's re-verification then costs minutes,
and merge-party timing decides the rest — don't chase it.

---

## Not mined deeply — do not assume

- **fuma-nama/fumadocs** (adopted 2026-11-17), **anomalyco/opencode** and
  **penpot/penpot** (WATCH): recent merges show live community lanes, but no
  conventions doc or mine exists yet. First contact = mine; no PR until then.

## The universal preventability table

| What reached review | The check that would have caught it |
|---|---|
| Wire-field constraint on a producer that means something else | Read the producer of every field ( argent #2001) |
| Red CI at review request | Run the repo's exact gate list; zero exceptions |
| Missing template section / manual-testing | Fill every section or say "not run" explicitly |
| PR converts a decided question | Quote the maintainer's latest ruling in your body |
| Self-close after silence | Never; wait for a human or withdraw politely |
| Doc invalidated by your diff | Cross-reference sweep + docs in the same patch |
| Title/label/CLA mechanics wrong | Read CONTRIBUTING + one recent merged PR body |
| Byte-level artifact drop | Boundary repro on the real path, or unverified |
| Competing fix opened | In-thread cross-check before opening |
| Force-push mid-review | Additive commits only |

## What "we're helping always" means mechanically

1. We arrive with the reviewer's first ten minutes already spent: green
   gates, filled template, repro ready, invariant stated.
2. We answer with receipts, not prose: SHA, counts, one re-check path.
3. We never spend a maintainer's time to re-derive what we can verify
   ourselves — a property of our diff we haven't checked is a debt, and the
   reviewer pays it.
4. We keep merge mechanics straight per repo (squash / merge commit / queue /
   QA batch) so no effort is wasted on a shape the repo won't accept.
5. When a repo's process is the bottleneck by design, we optimize our side
   of the pipe (template discipline, QA-readiness) and wait the rest out —
   impatience is cost transferred to their inbox.
6. A PR that would cost the reviewer more than rejecting it is withdrawn by
   us, not by them — that withdrawal is the help, not an admission.
