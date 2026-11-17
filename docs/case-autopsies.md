# Case autopsies — diff, review, prevented

The mine pass rates everything *after* review; this file reads each case as a
learning loop: **this was the diff → this is what the review found → this is
the check, knowledge, or action that would have caught it before review.**

Evidence: our own arc (`issues/`, DOCS/JOURNAL) + the 2026-11-17 mines
(`docs/research/*-raw.md`). Verbatim review text preserved. Prevention refs
are *inferences* — maintainers did not state them; where the fix was applied
at review time, the case is marked **caught at review** (count those with the
L-ladder in `docs/oss-playbook.md` §5). Approvals with no findings teach
nothing and are omitted.

## I. Our arc — the six most instructive cases

**A1. argent #2001 (ours)** — diff: `readCapped` declared-size cap for
artifacts (archives ceil at 2 GiB). Review: hubgan CHANGES_REQUESTED — the
wire `size` for a `.trace` folder is its stat entry (320 B vs 8.9 MB tar);
cross-machine download truncated, `traceFile` null, silently.
→ *Preventable by:* reading the producer (`register()`) + the sibling doc
comment (`resolveLocalFile: "size/mtime are meaningless for a dir"`) sitting
in the same file. → *Action:* producer-check on every wire field before
constraining on it; boundary repro or `unverified`. **Caught at review**, and
only because hubgan measured it. **Prevention rule P1.**
Deep dive on this case: `docs/research/2026-11-17-argent-2001-shadow-review.md`.

**A2. paradev #9821 (ours)** — diff: `fix/sidebar-pinned` + CLA sign-once.
Review: CLA PASS; 3 body defects (Fix for→Fixes #; upstream-CLA item missing;
checklist unlinked); CodeRabbit never re-completed. → *Preventable by:*
reading merged community PRs' bodies + the CLA comment flow before drafting.
→ *Action:* owner does the CLA-comment act (never the agent); one body edit
batch; retrigger once. **Prevention rule P2.**

**A3. storybook #37487/#37488 (ours)** — diff: two `CLI:` automigration
bugfixes. Review state: awaiting human (valentinpalkovic/ndelangen lane);
`agent-scan:automated` label (not blocking); Danger rests on labels we can't
set. → *Preventable by:* the conventions doc predicting exactly this path
instead of rediscovering it. → *Action:* ask in-thread for `bug` + `qa:skip`;
ever push additive-only; expect the three-stage bot to re-fire per push.
**Prevention rule P3.**

**A4. typegpu #3389 (ours)** — diff: throw-not-convert array-type guard.
Review state: none yet; #3323 (same fix) died of bot-only review + author
self-close. → *Preventable by:* building the maintainer's stated ruling
verbatim (iwoplaza 2026-11-05), quoting it, and never self-closing.
→ *Action:* `iwoplaza` asked at opening; wait; don't self-close under any
silence horizon. **Prevention rule P2/P4.**

**A5. open-design #9490 (ours)** — diff: `designFilesTabHidden` contract
propagation; full guard/typecheck/tests green; Looper reviews clean; nettee
APPROVED. → *Preventable by:* nothing — this is the shape working.
→ *Action:* still unmerged pending owner-approved queue time; **ledger
honesty: do not celebrate.** **Prevention rule P5.**

**A6. argent #2002 (ours)** — diff: destroy failed-upload read stream on
fetch reject (fd leak). → *Preventable by:* ulimit/full-disk simulation; not
yet exercised. → *Action:* run the fd-leak repro before any ready-for-review
claim; still draft; the exercise remains unproven for this fix.
**Prevention rule P2.**

## II. Blocking rounds — what review caught and how it could have been caught earlier

**B1. Argentinian byte semantics — PR #783** — diff: network-interceptor
body-size reporting. Review (hubgan, Pixel 7 emulator, API 34, RN 0.81.5):
1024 B octet-stream → main reports 1024 B, branch 2048 B; `Fetch 500 MB`
logged for zero-data requests; HEAD/304 cached Content-Length misreported;
107 vs 40025 B on the same gzipped Android/iOS response. Author rewrote the
interceptor; merged after 19.6d. → *Preventable by:* measuring before
patching; a harness that emits real bytes per platform. → *Action:* any
diff touching byte accounting ships with a measurement table.
**Prevention rule P1/P6.**

**B2. RN-release-drift regression — PR #1439** — diff: debugger flag for eval
on RN. Review (latekvo, running a Vega VVD): eval broke on RN ≤0.72 —
regression identical to the Vega incident; the flag was "almost added to
`0.76` but was dropped shortly before release." CHANGES_REQUESTED ×2 → fixed →
APPROVED. → *Preventable by:* checking release-branch reality of any flag
(searching RN source releases, not docs). → *Action:* device-matrix
statements: "works on 0.72–0.latest; excluded 0.72–0.75 because flag X never
shipped; verified on VVD + sim." **Prevention rule P6.**

**B3. Documentation truth drift — PR #954** — diff: flow-run doc/YAML
deletion. Review (latekvo): `flow-yaml.md:106` still says "flow-execute
documents their shapes" — untrue after the change; asked for cross-reference
sweeps. CHANGES_REQUESTED ×2. → *Preventable by:* `grep` every string the
diff invalidates — the sweep *is* the PR. → *Action:* deletion diffs carry
their sweep output in the body. **Prevention rule P7.**

**B4. Agent-misleading docs — PR #1172** — diff: docs for
`bootstatus`/`aria-current` semantics. Review (jwajgelt ×3):
`bootstatus <UDID> -b` boots *and* waits; `aria-current` semantics;
"let's not advertise that in the docs." → *Preventable by:* running the exact
command/value in the doc before writing it. → *Action:* docs claims get the
same RED→GREEN treatment as code. **Prevention rule P7.**

**B5. API-vs-CLI fallback — Paradev PR #9651** — diff: CLI-fallback handling
of an org-link edge. Review (saddlepaddle): "this should be an API fix, not
a CLI fallback." Author split: API fix → #9699 stacked; both merged
same-day. → *Preventable by:* layer-fit question first — *which layer owns
this decision?* — before writing. → *Action:* new-path PRs state the chosen
layer and why in one line; a CLI fallback that never had the case is a
tell. **Prevention rule P8.**

**B6. Wrong-decision conversion — TypeGPU PR #3302** — diff: convert
incompatible array types. Review (iwoplaza, 2026-11-05): "We want to throw
in this case" — closed, regardless of 8 passing tests. → *Preventable by:*
reading the issue thread's ruling and citing it. → *Action:* the ruling
decides; correctness arguments against a decision are a comment thread, not
a PR. **Prevention rule P9.**

**B7. Right code, zero human review — TypeGPU PR #3323** — diff: throw,
exactly as ruled. CI green; bots only; author self-closed after ~8 days
silent. → *Preventable by:* the wait protocol — bots don't approve here;
silence is latency, never a verdict. → *Action:* ping once a week; note the
ping in the body; never self-close. **Prevention rule P4.**

**B8. Maintainer-regression-hold — TypeGPU PR #3307** — diff: (unknown
shape) snapshot support. Review (aleksanderkatan): "Let's wait with this a
bit, we accidentally introduced some weird behavior" + `oxfmt --check` red +
empty `fn fn_1` snapshot. Resolved + re-approved in 14d. → *Preventable by:*
nothing about the diff — the repo regressed underneath it. → *Action:*
before pushing, ask in the issue "is main healthy this week?" — or pin to
the last green `main` commit. **Prevention rule P10.**

**B9. Exports-ESM-only — TypeGPU PR #2622** — diff: package.json exports for
`unplugin-typegpu`. Review (iwoplaza): ESM-only import/require conditions;
"just like the published package." → *Preventable by:* opening the published
package's `exports` and mirroring it. → *Action:* packaging diffs cite the
published artifact byte-for-byte. **Prevention rule P11.**

**B10. Unreasoned CHANGES_REQUESTED — TypeGPU PR #2549** — diff: (unknown).
Review (reczkok): no body; then "should be good now" APPROVED next day. →
*Preventable by:* nothing in the diff — review-without-body happens.
→ *Action:* ask "what specifically?" once, politely; never capitulate
blindly; never argue taste without data. **Prevention rule P2.**

**B11. Pushback-with-evidence survives — TypeGPU PR #3168** — diff: SDF
functions; cieplypolar CR (5 inline suggestions, edge-point handling).
Author fixed 4, kept the zero-angle gradient with the iquilezles reference
argument; iwoplaza APPROVED; cieplypolar never re-approved; merged
regardless. → *Preventable by:* not applicable — this *is* the system
working. → *Action:* counter only with repro + reference; expect approval
to land over a stale blocking review. **Prevention rule P9.**

**B12. CI-red-after-approval flip — Storybook PR #36754** — diff: nested
user-event act() wrappers. Review: three-stage APPROVED → CI found
`typescript-validation` red → bot flipped APPROVED→CHANGES_REQUESTED → author
pushed `4aad49e` → re-approved → merged. → *Preventable by:* never release
readiness at APPROVED; watch the full pipeline to green. → *Action:* "ready
k?. any-time" talk only after `circleci-completion` green; tell maintainers
which red checks (if any) are acceptable when asking. **Prevention rule P2.**

**B13. Architecture-in-review — Storybook PR #36231** — diff:
XDG_CONFIG_HOME support (+363/−31, 12 files). Review (Sidnioulz,
CHANGES_REQUESTED, after bot red Herring "that review bot is new…"): small
cleanup, dedup, partial-migration safety, config/state separation. 52d,
merged. → *Preventable by:* pre-agreeing the shape in an issue comment for
config/state changes — config and state are different layers.
→ *Action:* state-layer diffs separate config from state from day one.
**Prevention rule P8/P12.**

**B14. First-timer runtime verification — Storybook PR #37187** — diff:
Vitest story registration ordering. Review: three-stage bot — "For
first-time contributions, we ask for runtime evidence… The description says
the manual reproduction from #37090 has not been run yet." Author ran it;
merged. → *Preventable by:* running the issue's reproduction yourself and
attaching results. → *Action:* first PRs carry before/after runs inline, not
only unit counts. **Prevention rule P6.**

**B15. Label wall — Storybook PR #37044** — diff: Angular loglevel
validation. Review: no-code findings; only wall = no label permission
("I don't have permission to apply repository labels…"). Maintainers
applied `bug` + `qa:needed`; merged. → *Preventable by:* asking for the
label in the agent-scan reply, which is the workflow. → *Action:* labels are
requested, never applied. **Prevention rule P3.**

**B16. Fail-open auth — Open Design PR #8006** — diff: media-tool Bearer
token lane. Review (nettee, CHANGES_REQUESTED): `authorizationHeader.trim()`
reduces `Bearer ` → bare `Bearer`, fallthrough to browser project-authority
lane; fail-closed guarantee violated. Author confirmed and fixed in ~12 min.
→ *Preventable by:* a paranoid auth-path self-review — any trim/parse of a
credential header must deny on malformed input, verified by unit test.
→ *Action:* auth diffs include a malformed-input test. **Prevention rule
P1/P13.**

**B17. Duplicate-catalog invariant — Open Design PR #7777** — diff: remove
duplicate HOME_HERO_CHIPS entry. Review (PerishCode, CHANGES_REQUESTED):
"Please add the regression invariant … catalog cannot silently regain
duplicate IDs." Fixed same hour. → *Preventable by:* when deleting a
duplicate, shipping the uniqueness invariant test with the deletion.
→ *Action:* removal PRs carry the test that would have caught the original
bug. **Prevention rule P14.**

**B18. Blocking I/O on the async lifecycle — Open Design PR #7586** — diff:
manifest-backed artifact snapshots. Review (nettee, CHANGES_REQUESTED ×2):
(1) snapshot cap must apply *after* manifest classification; (2) sidecar
probing must stay async — up to 5,000 sync filesystem reads on the daemon
event loop. Fixed next day. → *Preventable by:* classifying then capping, in
that order, in one pass; I/O budget for lifecycle paths ≤ syscall count.
→ *Action:* daemon/event-loop diffs carry an I/O-count statement.
**Prevention rule P13.**

**B19. Empty-input freeze — Open Design PR #8141** — diff: ODEval/telemetry
Task-reply delivery. Review (mrcfps, DISMISSED): empty `artifactPaths: []`
froze `run-evidence.json`, re-attributing the visible Task reply to a Run
with no files. → *Preventable by:* the empty-input case for every artifact
enumeration; frozen-evidence is a fail-open class of bug.
→ *Action:* enumerate-every-empty-case test table in the body.
**Prevention rule P1/P14.**

**B20. Contract break + red workspace — Open Design PR #9504** (closed
unmerged 2026-11-17) — diff: DesignFilesPanel error state + retry;
`Fixes #9489`. Review path: lefarcen routed to QA queue; nettee found a
blocking compatibility regression — non-authoritative callers must keep
getting `[]` and only `requireAuthoritative` may throw — plus failing Web
workspace tests. Closed. → *Preventable by:* the full workspace test suite
(not just package-scoped); the non-authoritative contract restated *before*
patching. → *Action:* API-behavior-change PRs start from the existing
contract table, run the workspace suite, and restate both sides in the body.
**Prevention rule P1/P13.** († This is #2001's failure mode wearing a
different hat — regression both times was caller-contract breakage the
author didn't see.)

## III. Closed-unmerged deaths — the autopsies from absence

**C1. paradev #9821-style duplication cycle** (open-design twins): PRs
#9457 (xxiaoxiong) self-closed with "Superseded by #9307 — that PR already has
mrcfps APPROVED … I didn't notice." And #9436/#9433 opened twice for the same
plugin-i18n fix. → *Preventable by:* `gh pr list --search` on the issue
before branching; dedupe sweep part of the first hour. → *Action:* open your
PR only after the search prints nothing. **Prevention rule P15.**

**C2. Parallel-implementation collision — Open Design #9476** (Erikunha,
MiniMax ACP runtime): lefarcen heads-up within minutes — duplicate of #9075
(registry, env wiring, docs, icon path all collide). → *Preventable by:* the
same dedupe sweep, plus commenting "heads-up competitor exists" when two
implementations collide. → *Action:* first to open wins courtesy of silence
from us; second to open gets the courtesy of a cross-link.
**Prevention rule P15.**

**C3. storybook #37399** (imryanthedev, MCP CJS banner on Cloudflare
Workers; red Danger "PR is not labeled"; closed unmerged): closed reason not
documented in the timeline we can see → *unverified*; the visible tells:
`import.meta.url` undefined in Worker; label missing; no manual-testing
section. → *Preventable by:* the `#### Manual testing` section with a real
run, and the label ask. → *Action:* body completes the Danger checklist on
day one. **Prevention rule P3/P2.**

**C4. argent #1862** (pFornagiel, docs moved repositories) — no lesson; not
every closed PR is failure. Recorded to keep the ratio honest: community
closed-unmerged is rare and mostly self-inflicted duplication or
competition, not review-gating hostility.

**C5. paradev #9827 / #9843** — maintainer-side stacked/draft flows
(Kitenite/saddlepaddle); not community-gate signals; excluded from
aggregation.

## IV. What the five prevention classes reduce to

Counting II + III by failure class:

1. **Caller-contract breakage** (B1, B2, B10, B16, B19, B20) — 6 cases.
   *P1/P13*: enumerate the contract, all callers, all boundaries, before and
   after every wire/auth/artifact change. **This is #2001's class — the
   dominant, most-preventable class we now have evidence for.**
2. **Release/platform drift** (B2, B8) — 2. *P6/P10*: verify against release
   branches and current main, not docs or memory.
3. **Process mechanics** (B5, B9, B11, B12, B14 tested, B15, B17) — 7.
   *P2/P3/P9/P11*: title, labels, merge method, ruling quotes, wait
   protocol, invariant tests.
4. **Config/state & I/O discipline** (B13, B18) — 2. *P8/P13*.
5. **Documentation truth** (B3, B4) — 2. *P7*.
6. **Duplication/competition** (C1, C2, C3) — 3. *P15*.

The distribution is the diagnosis: **most prevented-at-review failures are
not intelligence failures — they are enumeration failures** — the caller
list wasn't written out, the empty case wasn't enumerated, the issue branch
wasn't checked, the release reality wasn't verified. Enumeration is
mechanical, hence teachable, hence mandated by the pre-review checklist in
`docs/reviewer-think-first.md`.

## V. The action — nine rules that fell out

- **P1.** Wire/auth/artifact diffs enumerate their callers and the empty
  case, and state the invariant the diff preserves.
- **P2.** Arrive with gates green *and* Danger/CLA questions resolved by
  reading one recent merged PR body first.
- **P3.** Labels are requested in-thread (`bug` + `qa:skip|needed`); never
  self-applied; ask once, then stop asking.
- **P4.** Wait protocol: bots don't approve; never self-close; one polite
  ping per week.
- **P5.** Merge honesty: an APPROVED is not a merged PR; ledgers say so.
- **P6.** Platform claims carry platform evidence (devices, VVD, Worker,
  Cloudflare) in the body.
- **P7.** Docs claims get RED→GREEN; every invalidated reference is swept
  and quoted.
- **P8.** Layer-fit first: which layer decides; split stacked if scope is
  the argument.
- **P9.** The maintainer's latest ruling is the law of the diff — quote it,
  build it; pushback is data, not re-litigation.
- **P10.** Check that main is healthy before blaming your diff for a red.
- **P11.** Packaging diffs mirror the published artifact exactly.
- **P12.** Config and state are different layers; separate them in the diff.
- **P13.** I/O in lifecycle paths is counted and minimized, async only.
- **P14.** Removal PRs ship the invariant test.
- **P15.** The first hour includes `gh pr list --search` dedupe; comment the
  cross-link when competition is unavoidable.

† Failure-class counts and prevention refs are syntheses from the mines; the
  quoted reviews are verbatim. Cross-repo generalization beyond these cases
is not asserted.
