# LEARNING.md — the learning log

Append-only. One dated line per learning: `YYYY-MM-DD — <what you now know>`.
A changed mind is a new line marking the old one superseded, never an edit.

- 2026-11-16 — Storybook merges PRs with merge commits, not squash: six recently
  merged PRs (#37391, #37411, #37393, #37427, #37454, #37314) all have a
  `Merge pull request #n ...` merge commit and carry 4–30 commits. A review-driven
  follow-up commit is normal; keep the PR open and do not force-push to reach one
  commit. Cleanliness means one concern per PR, not one commit per PR.
- 2026-11-16 — Greptile scores are commit-bound, not body-bound. On #37488 the
  only review was 3/5 on `36200fa`, and its inline P1s stayed visible after a
  code fix pushed as `a4102a2` because the new review had not posted yet. Fix the
  diff, push, then retrigger; a body rewrite cannot raise the score.
- 2026-11-17 — A field that crosses layers (web `saveTabs` → daemon `PUT
  /api/projects/:id/tabs` → `setTabs` → `normalizeProjectTabsState` → DB)
  is only as persisted as the weakest forwarding seam. On PR #9490 the web and
  db layers were green, yet the route handler destructured `tabs`, `active`,
  `browserTabs` and silently dropped `designFilesTabHidden`; reload persistence
  was broken. Unit tests on inner layers cannot see a dropped field at the
  HTTP seam — every new API-boundary field needs a route-level PUT/GET
  round-trip test.
- 2026-11-17 — Upstream-idiomatic process identity on Paradev is launch-id based
  (`SUPERSET_AGENT_LAUNCH_ID="<pid>-<epoch>"`, wrappers export it before exec).
  PR #9850 (fixing #9683) reads it via the existing procfs/`ps -E` env readers
  and cross-checks PID reuse with /proc btime+starttime (Darwin: `ps lstart`),
  −30 s/+5 s tolerance, NaN → pid-only match. Process-name matching is the
  fallback, not the primary. An announced claimant on the issue ("I'd like to
  take this one") is who maintainers expect the PR from.
- 2026-11-17 — A size cap taken from a declared size is wrong for directory
  bundles: the wire `size` for a trace folder is the folder's own stat entry
  (a few hundred bytes on macOS), not the archive body. PR #2001 (argent) capped
  downloads at it and silently dropped iOS traces for cross-machine `argent
  link` users. Fix shape (proposed in-flight): archives always take the hard
  ceiling, single files cap at the declared size. Local fast paths (same-machine
  reads) mask this class of bug — only the cross-machine path exercises it.
- 2026-11-17 — Looper (`nettee` on open-design, `runner=reviewer · agent=codex`
  per the review footer) is an LLM-driven repo reader, not a test runner or a
  diff-skimmer: it re-reads the whole PR plus the surrounding source on every
  push ("Re-reads the PR on every new commit") and posts inline threads until
  none are actionable. It caught the #9490 persistence gap by tracing the
  web→daemon→normalizer path the PR never showed. It verifies by inspection
  when dependencies are absent ("The focused test run could not execute in
  this prepared worktree… coherent on inspection") and approves accordingly —
  CI plus local green is still the executable proof. Review output is
  machine-checkable: outcome=blocking/clean lives in an HTML comment, and the
  review auto-re-fires on push. Implication: make the full data path visible
  in the PR (route/handler/normalizer, not just the diff's happy path) and
  never claim an end-to-end property the diff doesn't visibly wire.
- 2026-11-17 — A green suite proves nothing about the class of bug that lives
  at a machine boundary; PR #2001 was 321/321 green with the regression in it.
  Verify at the seam (wire, filesystem, network), not at the nearest
  convenient layer; a test file with only one value per dimension (every
  archive fixture at `size: 0`) is a coverage hole hiding in plain sight.
  Fix shape: archives take the hard ceiling, single files cap at the declared
  size; the full lesson is in `docs/research/2026-11-17-swe-learning-argent-2001.md`.
- 2026-11-17 — Before contributing to a target OSS repo, the contributor must
  heavily study that repo's merged PRs and review threads — the reviewer's
  reflexes are the repo's actual rules. Study is evidence, not taste: mine the
  ~30 most recent merged community PRs, extract gates/reviewers/merge method/
  body shape, date it, re-mine within 14 days, and refuse to open a PR without
  it (`docs/process.md` § Pre-contribution conventions gate).
- 2026-11-17 — ParadevAI/Paradev community merges: squash-only; 23/30 recent
  community PRs merged with zero human review; CI red is the real gate
  (saddlepaddle reviews CI first); size is no blocker (+10k/+21k merged);
  screenshots measurably faster reviews; zero labels on all 30 — labels are a
  Storybook thing, not Paradev; split scope problems into stacked PRs
  (#9651 → #9699); reasoned pushback doesn't block merge.
- 2026-11-17 — TypeGPU merges: squash everywhere (releases too); 26/27 recent
  community PRs needed ≥1 human APPROVED (iwoplaza merges ~all); #3265 merged
  with zero human approvals; CHANGES_REQUESTED is not a block (#3168 merged
  with cieplypolar's CR standing); long tail = maintainer latency, not size;
  small root-cause + red-first + exact-counts PRs merge in <1 d;
  maintainers hold community PRs during their own regressions (#3307).
- 2026-11-17 — Argent merges: squash 30/30, zero labels, no CLA/template; hubgan/filip131311/latekvo carry the merges; measurement-first reviews (devices, bytes, argv); docs same-PR or "no docs needed" line; first-time forks sit at action_required until a maintainer approves CI once; docs-accuracy nits block; maintainers fix forward on branches.
- 2026-11-17 — Staff-eng/OSS canonicals converge on: disclosure-required for tool-generated content, undefended AI output gets rejected without detailed review (kernel/Zig/curl), contributor-poker — maintainers bet on the person, earn re-merge; docs same patch (Django/kernel); never force-push after review starts; one polite bump after a week, no @-mention; our ≤3-day budget is a stop-loss, not repo expectation.
- 2026-11-17 — Storybook: merge commits always (47/47); reviewers are
  valentinpalkovic + ndelangen (shilman/yannbf/brendonco zero); new
  storybook-contribution-review[bot] runs Architecture→code-quality→Runtime
  verification per push and can flip APPROVED→CHANGES_REQUESTED on CI red
  (#36754); qa/manual-testing/title Danger failures bypass by maintainer
  discretion (9/30); ask for `bug` + qa label — authors can't self-apply
  (#37044); `review:verified` is maintainer-applied; agent-scan:automated
  does NOT block; CI is the real gate; CLI community bugfixes merge in 2–39h.
- 2026-11-17 — Owner correction: the merged-PR mine must be qualitative first —
  why the process is shaped this way, economics of maintainer attention —
  with numbers only as navigation. Verbatim review threads (5–10 per repo)
  are mandatory reading before analysis; the "why" synthesis now lives in
  `docs/oss-reading-guide.md` (human packet) and is enforced in playbook §2.
- 2026-11-17 — Reviewer-think-first, per repo: every tracked repo has a
  documented maintainer-attention budget (argent=hardware truth, paradev=CI
  as review, typegpu=one maintainer's taste, storybook=process-replaced
  judgment, open-design=batched QA after deep review) plus the preventable
  failures that reached them and the pre-review checklist that absorbs the
  cost we can absorb (`docs/reviewer-think-first.md`). We're helping always
  = arrive with the reviewer's first ten minutes already spent.
- 2026-11-17 — #2001 deep dive (`docs/research/2026-11-17-argent-2001-shadow-review.md`):
  the miss was not missing data — six in-repo signals existed; it was missing
  *posture* (never read the mined argent review culture: hubgan demands
  measurement), missing *fact* (never read `register()`), missing *truth*
  (never ran the wire path). The three-leg protocol: posture (mine + 5–10
  verbatim review threads), fact (producer check, callers enumerated,
  invariant stated), truth (boundary repro or explicit unverified). The mine
  cannot teach runtime facts — it teaches how to review the class; asking it
  for the answer is a category error.
- 2026-11-17 — One fact one home applies to checklists too: a shared lifecycle contract in `issues/CHECKLIST.md` with a one-line pointer per record beats 14 drifting copies; pointer sections go by `## Lifecycle checklist` when a record already owns a `## Checklist` heading for the PR body.
