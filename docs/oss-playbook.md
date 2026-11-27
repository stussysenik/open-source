# OSS contribution playbook (universal)

Applies to every external repo we touch — argent, Paradev, Storybook,
TypeGPU, Open Design, and whatever joins. Per-repo deltas live in
`docs/<repo>-conventions.md` or `docs/research/<date>-<repo>-precedent.md`;
evidence in `docs/research/`. This file owns the general doctrine; if an
instance contradicts it, the instance wins only until re-mined.

Written 2026-11-17 from argent #2001 (hubgan's review) and the Paradev
merged-PR sweep. Not a suggestion — the pre-contribution gate enforces it
(`docs/process.md` § Pre-contribution conventions gate).

## 1. Why this exists

Anyone can generate code. Merging is the only delivery that matters, and a
maintainer owes you nothing. A contribution that costs the maintainer more
time than rejecting it is negative value, however clever the diff. The
repo's merged past is the spec; greenfield instincts are how forks rot in
DRAFT forever. Zig's "contributor poker" is the positive twin (Loris Cro,
ZSF): maintainers bet on contributors, not on the contents of diffs — our goal
is to earn the *next* merge, not just this one.

## 2. The gate (before any repo, ever)

1. Mine the ~30 most RECENT merged community PRs (not the issue tracker,
   not memory): hard gates, title/body shape, who reviews, what they flag,
   merge method (merge vs squash), turnaround, maintainer-only labels,
   fork CI rules. `gh pr list --repo O/R --state merged --limit 30
   --json …` + per-PR reviews and inline comments. 30–60 minutes.
   Read 5–10 full review threads verbatim before the numbers — the counts
   tell you *what* merged; the reviews tell you *why the process is shaped
   this way*. A mine that produced counts without that understanding is a
   map without a legend, not a mining pass.
2. Write it down (dated) — the per-repo conventions doc — and index it in
   the clone's skill. A record not written is a rumour.
3. Re-mine when older than 14 days, when a review contradicts it, or when
   CI/gate behavior changes. First contact with a repo = the mine IS the
   first task.
4. Cannot reproduce the reporter's environment? Ship it named "unverified".
   Refusal beats false green.
5. Watch before work: a few days of issues/PRs tells you what this repo
   actually rewards; the GitHub Community Standards checklist (README, CoC,
   CONTRIBUTING, LICENSE, Security policy) is the first-contact read.
   Labels like `good first issue` / `help wanted` are the on-ramp —
   unlabeled work gets asked in-issue first (GitHub docs; opensource.guide).
6. Check for a related open PR before code (§12) and again before the push.
   Issue-timeline links and keyword search are hints, not the check.

## 3. Landing in an unfamiliar repo (first hour)

- Read CONTRIBUTING.md + PR template + last ~10 merged community PRs
  (author association ≠ MEMBER/OWNER/COLLABORATOR, not bots).
- Find the gate list before writing a line: package.json scripts,
  CONTRIBUTING's "run X before commit", CI workflow names.
- Reproduce a failing case first — a screenshot, a failing test, or exact
  clicks. Fix before you branch.
- Prefer labeled `good first issue` / `help wanted` over unlabeled work; if
  unlabeled, ask in the issue first (GitHub docs).
- Find how you'd be merged: CLA flow, squash vs merge commit,
  maintainer-only labels, "Allow edits from maintainers".

## 4. Making the change

- Smallest complete diff. One concern. Files counted before coding.
- RED first: the failing test exists before the fix; the test encodes the
  reporter's exact input.
- Smallest change that turns RED green. No new flags on existing functions
  (SRP mechanically: wrapper or distinct function). No new abstraction
  unless a seam exists and the repo already uses it.
- Docs ship in the same patch (or a "no docs needed" line says why).
- The PR description is self-contained — never make the reviewer reconstruct
  history; one logical change per patch; resist over-engineering (Google
  eng-practices: solve what needs solving now).
- Constrain by wire fields only after reading their producers.
- Deleting concepts beats adding lines. Distinct names over adjectives.
- Keep the reviewer's budget in mind: they have ~10 minutes.

## 5. Verification ladder (never skip a rung)

L0 — precautions: repo rules read; junk files identified; `dist/` rebuilt
from the exact tree (`rm -rf dist && tsc`); machine checked (disk, VMs,
container daemon) before code.
L1 — targeted tests: RED observed, fix applied, GREEN observed.
L2 — whole package: test suite, build, typecheck (strict), lint (heap
bumped if the repo's lint OOMs — say so), knip/circular-deps if configured.
L3 — merged state: rebased onto `origin/main`, everything re-run; confirm
no stale API (ours once conflicted with a same-week refactor — the merge
showed it, not CI, because fork CI waited on approval).
L4 — boundary reproduction: the exact path the reporter exercised —
container/Docker wire, cross-machine, real artifact; byte-level check
(`diff -r` for bundles; Content-Length sanity for streams). Make the repro
trivial for the maintainer: base commit, exact command, expected output —
and say explicitly what couldn't be run.
L5 — repo comprehension: read the producer side of every wire field and
trace the data lifecycle until you can retell it. This is what reviewers
see; you fake this at your peril.
L6 — honest evidence: the reply states what was run and what wasn't.

## 6. Code quality (universal floor)

- No silent failures: a swallowed error is worse than a wrong answer —
  at minimum name it in the PR body.
- No fake green: a green suite is only true for the layers it exercises;
  boundary claims need boundary evidence.
- No suppression (`any`, eslint-disable, `#[allow]`, `pass` over errors) —
  type the boundary or fix the type.
- New API fields ship with a round-trip test through the real boundary
  (PUT→GET through the HTTP handler), RED against the unpatched route.
- Artifact/byte integrity: `diff -r` or length checks; never "file exists".
- Comments carry *why*, not *what*; a review question answered becomes a code
  comment (Google/kernel practice); name good things in replies.
- Distilled, not compressed; remove concepts, not characters.

## 7. Repo classes and their signature gates

| Class | Example | Signature gate |
|---|---|---|
| Wire-driven native tools | software-mansion/argent | hardware/simulator evidence for native PRs; measurement-first reviews; docs in same PR; first-time forks at `action_required`; squash; no CLA/labels |
| Chat/desktop OSS (fast, bots triage) | ParadevAI/Paradev | CI green; CLA sign-once comment; zero labels; size unconstrained; squash merge |
| Docs/frontend CLI | storybookjs/storybook | Danger title (`^[A-Z].+:\s[A-Z].+$`), `#### Manual testing`, change-type+QA labels (maintainer-applied), merge commits |
| Compiler/library OSS | software-mansion/TypeGPU | `pnpm test` (types+style+circular-deps+attest), throws-vs-converts decided by maintainer |
| Issue-driven desktop app | nexu-io/open-design | reviewer re-reads full PR per push ("Looper"); full data path visible in PR; QA queue is the bottleneck; template sections mandatory |
| LLM/tool-generated-content policy repos | ziglang/zig; Linux kernel | disclosure required (tools, inputs, prompt); scrutiny ∝ generated share; undefended or undisclosed AI output = rejection/ban; only humans certify DCO sign-off |
| Scan/score-driven targets | onlook et al. | check last merged PR + docs status; merge-speed ≠ maintained |

## 8. The reviewer's feedback is the loop's next pass

Per-repo budgets, preventable-case lists, and pre-review checklists:
`docs/reviewer-think-first.md` — read it before requesting any review.

- Push, then one short inline reply: regression named, SHA, numbers,
  shortest re-check path. Receipts, not apology.
- If scope was the problem, split and stack PRs (Paradev #9651 → #9699).
- Reasoned pushback with data doesn't block merge — cite the design
  constraint or the test that pins it (TypeGPU throw, Paradev Platform.isPad).
- Reply day-of; a dark PR gets closed.
- Maintainers amend community branches in place — keep
  "Allow edits from maintainers" on; it measurably speeds review.
- Never force-push after review starts; amendments go into the *same* PR —
  never a new PR for the fixups (GitHub docs).
- Silent for a week → one polite bump, never an @-mention (GitHub docs,
  kernel). Grumpy ≠ personal; ignoring review is fatal (kernel).

## 9. How the playbook grows (self-learning, per repo)

OBSERVE (mine) → ENCODE (conventions doc + clone skill, dated) →
ENFORCE (this gate) → PRUNE (stale or contradicted fact fixed in the same
change, LEARNING.md line). Every merged PR you touch re-mined within 14
days. OBSERVE also credits re-invited contributors — the durable bet is the
person, not the diff; mine *who* gets re-merged, not just what merged.
LEARNING.md carries the portable facts; JOURNAL.md the decisions;
tasks/lessons.md the corrections. Update the index (`oss-repo-conventions`
skill) whenever the doctrine changes.

## 10. Time budgets (a target is not worth the wait)

Mine ≤ 60 minutes; first fix ≤ half a day; PR → merge ≤ 3 days of *our*
attention (Paradev median 13h; Storybook human-reviewed; argent blocked
until reviewer re-fires). That 3-day figure is our stop-loss, not a repo
expectation — canonical patience is 1–2 weeks with one polite bump before
walking. Exceeding twice → pick a different target; record why.

## 11. Anti-patterns (each observed this arc)

- Wagering on friendly fixtures (every archive test at `size: 0`).
- Green-before-it-was-green (stale `dist/`).
- Local-path masking (same-machine tests only).
- Unclaimed verification ("tested" — which layer?).
- Essay replies (reviewer's budget is minutes).
- Over-engineering — solving the problem that isn't needed yet (Google
  eng-practices).
- Undefended AI output — if you can't explain and defend the diff
  line-by-line, don't submit it; maintainers may reject it without detailed
  review (kernel tool-generated-content policy; curl's 2026 bounty shutdown
  over AI slop).
- Forking without reading (PRs opened before CONTRIBUTING, closed by CLA or
  Danger without anyone reading the code).

## 12. Related-open-PR check (before any push)

Default posture: code-ready local work is published, not parked. The only
automatic stop is a related open PR. The owner still authorizes every push
and PR creation; a parked branch must name the blocker that parks it.

Run the check twice — at triage and again immediately before the push. The
second run is the one that counts: #9683 was clear until an upstream PR
landed hours later
(`docs/research/2026-11-17-paradev-9850-9130-learning.md:117`).

1. Full set, paginated. A 30-result keyword search is not a check.
   `gh api "repos/O/R/pulls?state=open&per_page=100" --paginate
    --jq '.[] | "#\(.number)\t\(.title)\t\(.body)"'`
   Paradev carried 739 open PRs; one API page sees 30.

2. Primary source: the title/body reference map over every open PR.
   Extract `#<number>` and full `.../issues/<number>` links; map issue →
   PR. Paradev #4987 was missed by the issue timeline's `cross-referenced`
   events; the map found #9489
   (`issues/paradev/paradev-4987-blocked.md:21-26`).

3. Secondary scan, trigger only. Search distinctive identifiers from our
   diff — file paths, function names, exact error strings — in open PR
   titles/bodies with `gh search prs --repo O/R --state open`. A hit means
   open and read that PR. Keyword silence is not proof of no duplicate.

4. Read every candidate. Check state, `draft`, head SHA, `updated_at`,
   `gh pr diff`, and reviews. Same root cause or same function → DUPLICATE.
   Same issue, different symptom → RELATED-DIFFERENT, publish with a
   one-line note. Draft PRs still reserve the work; a stale draft is a
   judgment call, not a free pass.

5. A claim is not a PR. An issue comment like "I'm working on this" is a
   soft blocker: name it and decide. Never publish over an active
   maintainer claim by silence. A non-maintainer claim with no PR and no
   activity is evidence, not a veto.

6. Verdict in the issue record, with timestamp and the exact command:
   CLEAR — name the strongest contrary candidate and why it differs.
   DUPLICATE — do not push; keep the branch as reference; reconsider only
   if the PR closes without merge and the issue is still open.
   RELATED-DIFFERENT — publish; mention the other PR in the body.

7. After publishing, recheck at review time. A PR that appears later does
   not earn a second PR from us — reply in the existing thread.
