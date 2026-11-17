# Open Design — last ~30 merged community PRs (raw evidence)

Date: 2026-11-17 · nexu-io/open-design · read-only research · no PR/issue edits made.
Builds on `docs/research/2026-11-16-open-design-maintainer-precedent.md`; that file's load-bearing claims
re-checked where cheap: #9340 still OPEN, #7208 CLOSED-unmerged, #9450 merged 2026-11-13. Nothing contradicted.

## 0. Sample selection — read this first

- Query window: `merged:>=2026-07-20` (120 days). Total merged PRs: **908**.
  Bot authors: `app/open-design-crew` 239 + `app/open-design-release-bot` 340 = **579 (64%)**. Human-merged ≈ 329.
- **"Community" cannot be proven from outside the org.** `orgs/nexu-io/members` and `public_members` both return `[]`;
  `collaborators/<user>` returns 403 (same as prior research). Classification here is heuristic: excluded all
  bots, all authors of `[OPEND-…]`-titled PRs (Plane gate = internal accounts/ODCrew per CONTRIBUTING.md), all known
  insiders (alchemistklk, qd1993102, Siri-Ray, PerishCode, lefarcen, mrcfps, joeylee12629-star, AmyShang-alt,
  nettee, itscheems — nettee/PerishCode also post Looper-agent reviews, see §4), then the ~30 most recently
  MERGED by `mergedAt`.
- Enumeration is incomplete: `search/issues` best-match pagination without `sort=created` overlapped; ~808 unique
  of 908 seen; 159 unique community candidates identified. The 30 below are the newest by merge date — older
  community PRs (Jul–Sep) are under-represented in this sample. **Flag: small-community set ≈ 159 in 120 d
  (unverified exact count).**
- `Ivy-ting`/`ivy-tinggg` reclassified as insider/QA (merged 11 of 30 by them, runs QA, empty-body approvals);
  an earlier draft included their #8875 and was corrected to #8006.
- Heuristic failures possible: a NeXu employee using a personal account with no Plane ticket would pass as
  "community". #8141 (lbjzz-hash, `+1661/-39`, ODEval/native-client telemetry) smells internal but the profile
  shows no NeXu affiliation — kept with this flag.

## 1. The 30 (mergedAt desc)

| # | Title (truncated) | Author | Merged | +/− files | Labels | created→merged |
|---|---|---|---|---|---|---|
| 8705 | fix(web): count the discovery wheel once in the scroll probe | HaiYangBG1 | 11-16 | +279/−7 9f | size/M,risk/medium,type/bugfix,validated | 822.5h |
| 8796 | fix(daemon): keep listing-time scaffolds out of agent-managed design systems | marcodellemarche | 11-16 | +51/−2 2f | size/S,risk/high,type/bugfix,validated | 758.2h |
| 9241 | fix(contracts): keep comment identity helper callable after minification | danpetrv | 11-16 | +47/−1 2f | size/S,risk/medium,type/bugfix,validated | 376.5h |
| 9057 | fix(download): cancel discarded response bodies before retrying | sxl-lucky7 | 11-16 | +250/−11 2f | size/M,risk/medium,type/bugfix,validated | 544.4h |
| 8397 | fix(web): restore scrolling for the design-system preview kit tab | lixiaoshuang79 | 11-16 | +115/−1 3f | size/M,risk/medium,type/bugfix,validated | 1295.4h |
| 9106 | fix(plugins): reject until expressions with a missing logical operand | PratikRai0101 | 11-16 | +110/−12 3f | size/M,risk/high,type/bugfix,validated | 470.3h |
| 8794 | fix(daemon): preserve leading YAML frontmatter in withDesignSystemHeader | aazminu | 11-13 | +82/−4 2f | size/S,risk/high,type/bugfix,validated | 685.7h |
| 9060 | fix(daemon): grant verified task-profile access with OpenCode read-only rules | HaiYangBG1 | 10-29 | +1014/−17 23f | size/L,risk/high,type/bugfix,validated,needs-product-review | 93.9h |
| 9063 | test(daemon): separate Pi natural exits from forced shutdown | HaiYangBG1 | 10-27 | +118/−2 7f | size/M,risk/high,type/chore (no validated) | 37.7h |
| 7619 | fix(daemon): honor active workspace in MCP bridge | roian6 | 10-21 | +42/−1 2f | size/S,risk/high,type/bugfix,validated | 1244.4h |
| 7597 | fix(daemon,web): forward pure plugin applies and honor persisted capability grants | lorenzozanee | 10-16 | +83/−12 9f | size/S,risk/high,type/bugfix,validated | 1140.2h |
| 8002 | fix(sidecar): bound macOS private IPC socket paths | abhi-zit77 | 10-13 | +115/−3 2f | size/M,risk/medium,type/bugfix,validated | 780.3h |
| 8622 | docs: document headless BYOK runs over REST | HaiYangBG1 | 10-13 | +190/−0 3f | size/M,risk/low,type/docs (no validated) | 91.0h |
| 8539 | fix(packaged): forward OD_JSON_IPC_TRACE to sidecars | gabrielhmsantos | 10-13 | +11/−0 2f | size/XS,risk/high,type/bugfix (no validated) | 298.8h |
| 8178 | fix(daemon): allowlist the active skill root for external_directory | aron-intframe | 10-08 | +246/−0 4f | size/M,risk/high,type/bugfix,validated | 541.3h |
| 8160 | fix(daemon): retry transient OAuth refresh contention | Marinski | 10-08 | +214/−0 5f | size/M,risk/high,type/bugfix,validated | 551.0h |
| 8409 | fix(web): reveal full model names on hover in model pickers | PratikRai0101 | 10-08 | +142/−2 6f | size/M,risk/medium,type/bugfix,validated | 350.4h |
| 8283 | fix(packaged): treat Chromium ERR_NO_BUFFER_SPACE as local resource exhaustion | chenlei-github | 10-08 | +20/−1 2f | size/S,risk/high,type/bugfix,validated | 460.1h |
| 7777 | fix: remove duplicate web-clone chip in HOME_HERO_CHIPS | matthew6s | 10-08 | +16/−23 2f | size/S,risk/medium,type/bugfix,validated | 804.9h |
| 8119 | fix(daemon): keep pi's config-directory override across a config save | L4XB | 10-08 | +72/−1 3f | size/S,risk/high,type/bugfix,validated | 573.0h |
| 8253 | fix(daemon): correct the lintArtifact JSDoc parameter | simpleqt | 09-22 | +1/−1 1f | size/XS,risk/high,type/bugfix,skip-validation | 112.5h |
| 8255 | docs(daemon): drop the citations to the nonexistent brand-framework doc | simpleqt | 09-22 | +3/−5 1f | size/XS,risk/high,type/docs (no validated) | 112.3h |
| 8024 | fix(od-next): keep the Run input access root writable for sandbox teardown | arqueon | 09-22 | +93/−3 2f | size/S,risk/high,type/bugfix,validated | 268.6h |
| 7586 | fix(daemon): count manifest-backed artifacts in run snapshots | arccat-114 | 09-20 | +244/−17 2f | size/M,risk/high,type/bugfix,validated | 531.6h |
| 8141 | fix(telemetry): preserve complete Task evidence and feedback delivery | lbjzz-hash | 09-17 | +1661/−39 28f | size/XXL,risk/high,type/bugfix,validated | 53.0h |
| 7612 | fix daemon automation CLI ReferenceError before subcommand dispatch | johnkattenhorn | 09-16 | +22/−9 2f | size/S,risk/high,type/bugfix,validated | 399.4h |
| 7906 | fix(i18n): translate French design system flow copy | davezfr | 09-15 | +166/−166 1f | size/M,risk/low,type/bugfix,skip-validation | 162.4h |
| 7974 | fix(daemon): prefer direct Copilot CLI during detection | tony-box | 09-15 | +58/−2 2f | size/S,risk/high,type/bugfix,validated | 125.5h |
| 7756 | fix(i18n): translate French Library and Memory copy | davezfr | 09-15 | +162/−162 1f | size/M,risk/low,type/bugfix,skip-validation | 277.7h |
| 8006 | fix(daemon): keep proxy Basic credentials off the media wait tool-token lane | readwrightexecute | 09-14 | +76/−4 2f | size/S,risk/high,type/bugfix,validated | 83.2h |

Totals: median created→merged **429.7h (~18d)**; mean 468h; min 37.7h; 9/30 ≤ 7d. Labels: type/bugfix 27, type/docs 2, type/chore 1; risk/high 20, risk/medium 7, risk/low 3; `validated` 23, `skip-validation` 3 (7906, 7756, 8253), neither 4 (9063, 8622, 8539, 8255); one `needs-product-review` (9060). Merge-party batches: 09-15/16, 09-22, 10-08, 10-13, 10-16, **11-16 (6 merged 09:09–11:46 by ivy-ting)**. Merged-by: nettee 10, AmyShang-alt 9, ivy-ting/ivy-tinggg 11 — **zero community self-merges**.

## 2. Merge method (recent merges)

- 9/9 sampled community merge commits are **single-parent squash** commits titled `<subject> (#N)`
  (aa9a369 #8705, 714ea53 #8796, beacaae #9241, 6cd4151 #9057, fbea39f #8397, d7a57ec #9106,
  93cfde4 #7619, 9df742b #9060, 325494e #9063). Repo merge settings not visible via API (null —
  limited viewer), method inferred from parents+subject; consistent with CONTRIBUTING.md:
  "No squash-during-review. Push fixups; **we'll squash on merge**."
- Merging goes through a **merge queue**: `github-actions[merge-queue-ci-failure]` ejections on
  #7974 (E2E Vitest) and #8024 (UI P0); `dequeued … MERGE_CONFLICT` on #7906 —
  all three later landed via re-queue/manual merge.
- On every community merge the `open-design-release-bot` cherry-picks onto release branches
  (#7619→v0.26.1 #8941, #9060→v0.27.0 #9158, #8141→v0.23.0 #8220 kept-conflicts).

## 3. Review flow and who reviews

Order observed on nearly every PR (usually minutes; sometimes hours):

1. **lefarcen** (triage, un-stamped humans): thanks + routes to pool review; often
   "Queued for QA validation — … Nothing is needed from you right now"; flags missing
   template sections concretely (e.g. #8283: tick Default behavior change, add Bug-fix
   verification note, add Validation results; #8397: add a distinct `Validation` section —
   author added same day; #7777 / #7586 / #8397 / #8160: fill Validation/checklists);
   posts "Heads-up: #N also open against the same area" for competing fixes
   (#7619 vs #7664/#7672 — closed by their authors 09-01; #7612 vs #7615/#7709/#8088; #7586 vs #7673).
2. **Pool review ≈ minutes later**: nettee / PerishCode / mrcfps with **Looper agent stamps**
   (`<!-- looper:review id=reviewer:loop_… head=… outcome=clean|blocking|non_blocking --> …
   Powered by Looper · runner=reviewer · agent=codex — An autonomous AI dev team for your GitHub
   repos`). Looper-stamped reviews: nettee 17, PerishCode 17, mrcfps 6. Whether those accounts
   are human-driven agent runners or pure bots is **unverified**; their content is deep
   verification (file/line-level walks, re-runs of claimed tests, premise checks with local repro —
   e.g. chaitanya-y20 rebuilt `COMMENT_IDENTITY_HELPERS` with esbuild to confirm #9241's premise).
   Unstamped reviews: AmyShang-alt (11, QA-oriented), ivy-ting/ivy-tinggg (14, empty body after QA
   pass), lefarcen (10, triage), mrcfps (9), chaitanya-y20 (2, external SWE, unaffiliated),
   copilot-pull-request-reviewer (2, "quota limit" — wired but not usable), Siri-Ray (1).
3. **QA gate**: any PR touching a user-visible path gets `needs-validation`; ivy-ting / AmyShang-alt
   run a manual QA on macOS/Windows, post a structured "QA passed on `<sha>`" comment with concrete
   evidence (probes, test counts, fault injection — see #8705, #8160, #8178, #8283, #8409, #7777,
   #9057, #9106, #9241, #8397, #8006), add `validated`, then merge in the next batch.
   Docs/test-only/i18n/comment-only PRs skip QA (`skip-validation`: 7906, 7756, 8253; no label:
   9063, 8622, 8539, 8255 — merged fast by nettee without QA).
4. **Merge click**: only `ivy-ting`/`ivy-tinggg`, `nettee`, `AmyShang-alt`. First merged community
   PR triggers an `open-design-bot` "📡 You just leveled up to **Giotto**" contributor card comment.

Review volume (31 files, 30 PRs + #8006): **91 reviews = 70 APPROVED (many empty), 3 CHANGES_REQUESTED,
17 COMMENTED, 1 DISMISSED**; ~3.0 reviews/PR; 174 issue comments. All four blocking rounds were
resolved and merged: #7777 (PerishCode, catalog uniqueness invariant, fixed same hour),
#7586 (nettee, snapshot budget after classification + async I/O, fixed next day), #8006
(nettee, malformed Bearer falls through to browser authority lane, fixed in ~12 min),
#8141 (mrcfps, `artifactPaths: []` froze `run-evidence.json` re-attributing Task reply, fixed).

## 4. Verbatim reviewer flags (adoptable for conventions)

- nettee, CHANGES_REQUESTED on #8006: "One blocking authorization regression is noted inline:
  malformed Bearer authentication can now fall through to the browser project-authority lane."
  Inline (`apps/daemon/src/routes/media.ts:1166`): "`authorizationHeader.trim()` reduces an HTTP
  `Authorization: Bearer ` field to `Bearer` … This violates the stated fail-closed guarantee for
  malformed Bearer credentials".
- PerishCode, CHANGES_REQUESTED on #7777: "The duplicate entry is removed and the retained
  `web-clone` definition preserves the intended automatic-default metadata. Please add the
  regression invariant noted inline so this catalog cannot silently regain duplicate IDs."
  Inline (`apps/web/src/components/home-hero/chips.ts:290`): "Add a catalog-wide uniqueness
  regression test for `HOME_HERO_CHIPS` IDs … they would not prevent the same React-key and lookup
  ambiguity from returning."
- nettee, CHANGES_REQUESTED on #7586: "I found two issues in the new manifest-backed snapshot
  path: one can still drop a valid artifact after the untracked-file budget is full, and the other
  adds blocking filesystem I/O to the normal async lifecycle. Please address the inline comments
  before merge." Inlines (`apps/daemon/src/run-artifact-fs.ts:254-255`): "Blocking — apply the
  snapshot cap after manifest classification" / "Blocking — keep sidecar probing asynchronous on the
  async run path … up to 5,000 synchronous filesystem reads on the daemon event loop".
- mrcfps, DISMISSED on #8141: "One regression on this head needs a fix before merge: request Runs
  with empty `artifactPaths` now freeze `run-evidence.json` from the shared assistant message and
  enqueue object delivery. That fails the existing ownership test and can stamp the visible Task
  reply onto a Run that produced no files."
- lefarcen, triage on #8705: "This changes the chat scroll path, so it has been marked for a
  manual QA pass before merge. Nothing is needed from you right now." (Repeated verbatim on ~20 PRs.)
- ivy-ting, QA on #8705: "**QA passed on `d09cb559`.** … one trusted 240 px wheel event over the
  chat log registered as two events / 480 px on the base and one event / 240 px on this head."
- chaitanya-y20 (external), #9241: "I checked the premise of this change on `main` instead of
  reading it, and it holds … Bundled … with esbuild (bundle: true, minify: true, format: 'cjs')…"

## 5. Author response style

- Immediate ack + fix fast: readwrightexecute on #8006 — "Good catch @nettee — confirmed and
  fixed in `02a49c09f`. I reproduced it before changing anything. … it was exactly the downgrade
  you described, not just a classification nit" (fix inside ~12 min).
- Red→green evidence in-thread: matthew6s #7777 — "Added the catalog-wide uniqueness invariant …
  it fails on `main` with the duplicate present and passes with the deletion." aron-intframe #8178:
  re-ran reviewer claims on a clean clone ("Falsification, one half at a time"). Marinski #8160:
  replied post-merge with full `pnpm guard`/`typecheck`/red-green results after lefarcen asked for
  a Validation section.
- Self-flag competing work before maintainers have to: PratikRai0101 #9106 — merged #8662 locally
  to prove the two fixes don't conflict; roian6 #7619 — re-derived `.git merge-tree` results every
  few days for 7 weeks, plus ~15 "heartbeat" comments holding the approved head unchanged.
- Polite chases for merge time go unanswered-by-design: chenlei-github on #8283 ("approved and
  CI-green since Saturday … is there an ETA — or anything else you need from this side") →
  lefarcen: merge time can't be committed to, nothing needed from your side. gabrielhmsantos
  #8539 got an `pr-author-inactivity:reminder` bot ("PRs with no human activity for more than
  5 days may be closed automatically, but they can be reopened") — did not block merge here.
- L4XB #8119 pre-wrote the QA script ("here is the short version of what to exercise …") — goodwill/useful pattern.
- Conflict holds: mrcfps holds reviews while conflicts exist (#8141 "I'll take another look" after
  author resolves). Approvals do not survive conflict.

## 6. Does small merge faster? (size vs turnaround, n=30)

- By size label: size/XS (n=3) median **112.5h**; size/S (n=12) **516.5h**; size/M (n=12) **536.5h**;
  L (n=1) 93.9h; XXL (n=1) 53.0h. Pearson r(ordinal size, hours) = **−0.08** — no size→speed signal.
- What actually predicts merge speed: (a) `skip-validation`/docs/test-only/comment-only PRs that
  bypass QA (#9063 37.7h, #8622 91.0h, #8253/#8255 ~112h, #7906 162h); (b) **merge parties** — when
  ivy-ting/AmyShang-alt close a QA batch, everything QA-green merges within minutes regardless of
  size (11-16: #9106 size/M merged 09:09→09:21; #8705 risk/medium merged 11:24→11:46).
- The queue dominates everything: #8397 approved 2026-09-23T10:12 → merged 11-16 (54 days in QA
  queue); #7619 approved 08-30 → QA'd 10-21 → merged 13 min after QA (52.8 d); #7597 47.5 d;
  #8002 780 h. So "small PRs merge faster" is only true insofar as small PRs are docs/XS which skip
  QA. Evidence: XS-vs-S/M medians + same-batch merges at equal size.
- Reviewer turnaround on first pass is uniformly minutes-to-hours (mrcfps #9057 17:11→17:19;
  PerishCode #8002 14:36→14:45; nettee #8283 03:11→03:20; chaitanya-y20 #9241 10-31→11-03).

## 7. CONTRIBUTING.md and PR template (repo HEAD; local clone copies verified identical via `diff -q`)

CONTRIBUTING.md (333 lines; no `.github/CONTRIBUTING.md`, API 404): one concern per PR; Plane gate
scoped to internal accounts and ODCrew — **external contributors exempt**; emergency bypass =
`lefarcen` or `mrcfps` with `quality-bypass: <reason>` in review; every template section required
(Why / What users will see / Surface area / Screenshots if UI / Bug fix verification if bug fix /
Validation) — "Empty sections earn a 'please fill in' reply"; no squash-during-review, "we'll
squash on merge"; no CLA (Apache-2.0); We don't accept: vendoring model runtimes, frontend
rewrites, daemon-serverless, non-contract telemetry; ≥20 merged PRs + account checks → Maintainer
path; "the highest-leverage contributions are usually one folder, one Markdown file".

PR template (`.github/pull_request_template.md`, 70 lines): mandatory `Fixes #` link block (deletable
if no issue), `## Why` (use case + pain), `## What users will see` (user terms, skip-able only with
"None"), `## Surface area` checkbox set (UI / Keyboard / CLI / API-contract / Extension point /
i18n / top-level dep / Default-behavior-change / None), `## Screenshots` (entry-point first, if UI),
`## Bug fix verification` (red on main → green on branch; explain if no cheap red spec),
`## Validation` (default minimum `pnpm guard` + `pnpm typecheck` + package-scoped tests).

## 8. Implications for a PR conventions doc (raw, unfiltered)

- Open PR ready-to-review, every template section filled, `Fixes #` only for issues you truly close.
- Expect ≤24h (usually <1h) triage from lefarcen; expect the **QA queue**, not the reviewer, to be
  the bottleneck — weeks, not days, especially for runtime paths; `skip-validation` is granted only
  for docs/test/i18n/comment-only diffs.
- Body must be falsifiable: red→green test named, plus commands actually run with counts.
  Empty sections and missing checklists get flagged before pool review.
- Handle competing fixes proactively (`#` cross-links, local merge checks) — maintainers post
  "Heads-up" comments within minutes; duplicate tracks get consolidated or closed by authors.
- Do not chase merge time in-thread; chase CI instead (re-run requests, precise failure triage).
  Author repro precision is rewarded; reviewers merge on `validated` + green CI + no conflicts.
- Expect the Looper/Codex reviewer layer to find one blocking edge per PR (4/30 CHANGES_REQUESTED +
  1 DISMISSED, all fixed and merged); answer with a repro and the fix SHA, not prose.
- Squash merge; no squash-during-review; push fixups and let merge handle it.
- Community contributors are **not** self-merging — merges clicked by 4 named GitHub accounts only.

## 9. Unverified / flags

- Org membership unverifiable (public_members []; collaborators 403); community set is a
  heuristic, ~159 identified, list incomplete (search pagination instability; ~100/908 unseen).
- `nettee`, `PerishCode`: Looper-stamped reviews ("autonomous AI dev team") — human-operated or bot,
  unverified; bodies re-verify premises with tooling; chaitanya-y20 is an external human SWE.
- #8794 merged with `validated` but **no visible QA comment** on the PR; #8539/#9063/#8622/#8255
  merged without `validated` and without QA evidence (all docs/test/XS — fast lanes).
- #8141 classification uncertain (NeXu-adjacent telemetry work by non-affiliated-looking account).
- Repo-level `merge_commit`/`squash` settings return null to this viewer; squash inferred from
  parents + subject + CONTRIBUTING.
- QA is recorded by ivy-ting / ivy-tinggg / AmyShang-alt with different evidence depth; no QA
  sign-off was required or posted for docs/test paths.
- Prior doc's #9340 still OPEN and #7208 still CLOSED-unmerged (re-checked 2026-11-17);
  #9481 still untouched by any PR.

## Sources

```bash
# window enumeration (best-match search; unstable pagination — use sort=created next time)
gh api 'search/issues?q=repo:nexu-io/open-design+is:pr+is:merged+merged:%3E=2026-07-20+-author:app/open-design-crew+-author:app/open-design-release-bot&per_page=100&page=N'
gh api 'search/issues?q=repo:nexu-io/open-design+is:pr+is:merged+merged:%3E=2026-07-20&per_page=1' --jq .total_count   # 908
gh api 'search/issues?q=...+author:app/open-design-crew&per_page=1' --jq .total_count                              # 239
gh api 'search/issues?q=...+author:app/open-design-release-bot&per_page=1' --jq .total_count                        # 340
gh api orgs/nexu-io/members --paginate --jq '.[].login'        # []        (expected empty)
gh api orgs/nexu-io/public_members                             # []
gh api users/<login> --jq '{company,name,created_at,bio}'      # per-author classification (list in §0)
gh pr list --repo nexu-io/open-design --state merged --limit 40 --json number,title,author,mergedAt,additions,deletions,changedFiles,labels
gh pr view <N> --repo nexu-io/open-design --json reviews,comments,mergedBy,labels,body,mergeCommit
gh api repos/nexu-io/open-design/pulls/<N>/comments             # inline review comments
gh api repos/nexu-io/open-design/commits/<merge sha> --jq '{parents: (.parents|length), msg: .commit.message}'
gh api repos/nexu-io/open-design/contents/CONTRIBUTING.md --jq .content | base64 -d   # ≡ local diff -q clean
gh api repos/nexu-io/open-design/contents/.github/pull_request_template.md --jq .content | base64 -d              # ≡ local clean
gh api repos/nexu-io/open-design/contents/.github/CONTRIBUTING.md                                                   # 404
```
Per-PR snapshots quoted above were captured 2026-11-17 via the second/third commands
(files staged under /tmp/deepdive/<N>.txt at time of writing, not committed).
Links: `https://github.com/nexu-io/open-design/pull/<N>` for every # in §1; issues referenced:
#6186, #7579, #7611, #7613, #7985, #8004, #8093, #8159, #8173, #8238, #8407, #8503, #8704, #8791, #8792, #9061, #9240, #9047, #9049, #9062, #9073,
#7673, #7664, #7672, #7615, #7709, #8088, #8662.
