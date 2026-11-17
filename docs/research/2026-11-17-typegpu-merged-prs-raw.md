# TypeGPU merged community PRs — raw evidence (2026-11-17)

Raw mining of merged, non-org-member, non-bot PRs in `software-mansion/TypeGPU`
since 2026-05-21. No repo files were edited; all data via `gh` read-only.
Companion to `docs/typegpu-pr-conventions.md` (which covered open/failed PRs).

## Sources

- `gh pr list --repo software-mansion/TypeGPU --state merged --limit 200 --json number,title,author,mergedAt,additions,deletions,changedFiles,labels` (worked back to 2026-08-21)
- `gh api -paginate "search/issues?q=repo:software-mansion/TypeGPU+is:pr+is:merged+merged:>=2026-05-21&per_page=100&sort=created&order=desc&page=N"`, N=1..5 → 417 merged PRs since 2026-05-21 (`.total_count` = 417)
- `gh pr view <n> --repo software-mansion/TypeGPU --json number,title,author,createdAt,mergedAt,additions,deletions,changedFiles,labels,body,reviews,comments,mergedBy,mergeCommit,url` for the 27 community PRs (saved under `/private/var/folders/3k/srd3hkwx14v758g291s_7_n40000gn/T/opencode/prs/<n>.json`)
- `gh api repos/software-mansion/TypeGPU/pulls/<n>/comments` for inline review threads (#3307, #3168, #2622)
- `gh api repos/software-mansion/TypeGPU/commits/<sha>` for merge-method check
- `gh api orgs/software-mansion/members/<u>` (204/404), `gh api users/<u>` (bio/company) for affiliation
- `gh api orgs/software-mansion/members --paginate` → 58 public members; `gh api repos/software-mansion/TypeGPU --jq .allow_*` → all null
- `gh api repos/software-mansion/TypeGPU/contents/CONTRIBUTING.md` and `/contents/.github`
- Links: PRs e.g. https://github.com/software-mansion/TypeGPU/pull/3317

## Scope and judgment calls

417 merged PRs since 2026-05-21. Dropped as Software Mansion (evidence):
iwoplaza/reczkok/cieplypolar (company `@software-mansion`), mishablablabla
(company "Software Mansion"), aleksanderkatan (org public member, 204),
p-malecki and halskiszymon (bio "Software Engineer @software-mansion"),
**vende11s (bio "SWE @ Software Mansion | CS @ AGH University", 14 merged PRs —
excluded; his #3338/#3232 exist and are SM work)**. Bots dropped: pullfrog[bot] (6),
dependabot[bot] (1).

27 community PRs inspected in detail (author count below 30). Included but
flagged: wcandillon (William Candillon — no company listed, likely ex-SM;
#2730), Sullyvahnn-v2, 7487 (no names/orgs). All others list no SM affiliation.
Every author-selection call here is a judgment call; none of the 27 is a public
org member.

## Per-PR table (all 27, newest first)

| PR | author | +/- | files | created→merged | open d | reviews |
|---|---|---|---|---|---|---|
| [#3349](https://github.com/software-mansion/TypeGPU/pull/3349) | Kaleidosium | +108/-11 | 2 | 11-09→11-12 | 3.3 | 3 |
| [#3317](https://github.com/software-mansion/TypeGPU/pull/3317) | RaphaelFakhri | +22/-7 | 2 | 11-03→11-04 | 0.9 | 4 |
| [#3307](https://github.com/software-mansion/TypeGPU/pull/3307) | Aquel32 | +239/-9 | 4 | 11-02→11-16 | 14.2 | 15 |
| [#3275](https://github.com/software-mansion/TypeGPU/pull/3275) | RaphaelFakhri | +53/-0 | 2 | 10-25→10-26 | 1.4 | 5 |
| [#3265](https://github.com/software-mansion/TypeGPU/pull/3265) | thejustinwalsh | +19/-6 | 5 | 10-23→10-23 | 0.5 | 1 |
| [#3258](https://github.com/software-mansion/TypeGPU/pull/3258) | Kaleidosium | +278/-22 | 5 | 10-22→10-24 | 2.0 | 5 |
| [#3257](https://github.com/software-mansion/TypeGPU/pull/3257) | Kaleidosium | +369/-22 | 3 | 10-22→10-24 | 2.0 | 5 |
| [#3252](https://github.com/software-mansion/TypeGPU/pull/3252) | bercedev | +57/-22 | 3 | 10-21→10-26 | 5.1 | 6 |
| [#3200](https://github.com/software-mansion/TypeGPU/pull/3200) | oxura | +90/-23 | 3 | 10-15→10-23 | 8.4 | 11 |
| [#3189](https://github.com/software-mansion/TypeGPU/pull/3189) | thejustinwalsh | +361/-10 | 4 | 10-14→10-15 | 1.6 | 7 |
| [#3168](https://github.com/software-mansion/TypeGPU/pull/3168) | LEKKALAGANESH | +263/-1 | 8 | 10-07→10-10 | 3.2 | 27 |
| [#3151](https://github.com/software-mansion/TypeGPU/pull/3151) | dchaudhari7177 | +109/-2 | 3 | 10-03→10-06 | 3.0 | 7 |
| [#3142](https://github.com/software-mansion/TypeGPU/pull/3142) | Abhirup0 | +33/-5 | 3 | 10-01→10-01 | 0.2 | 4 |
| [#3085](https://github.com/software-mansion/TypeGPU/pull/3085) | ihsandeniz | +50/-50 | 1 | 09-27→09-28 | 1.0 | 4 |
| [#3073](https://github.com/software-mansion/TypeGPU/pull/3073) | Sullyvahnn-v2 | +58/-11 | 7 | 09-24→09-28 | 3.9 | 4 |
| [#2996](https://github.com/software-mansion/TypeGPU/pull/2996) | 7487 | +122/-10 | 4 | 09-07→09-08 | 0.8 | 5 |
| [#2964](https://github.com/software-mansion/TypeGPU/pull/2964) | oxura | +189/-25 | 6 | 09-02→10-02 | 30.3 | 13 |
| [#2946](https://github.com/software-mansion/TypeGPU/pull/2946) | huytdps13400 | +118/-31 | 4 | 08-30→09-08 | 9.6 | 8 |
| [#2933](https://github.com/software-mansion/TypeGPU/pull/2933) | huytdps13400 | +66/-24 | 3 | 08-26→11-15 | 80.6 | 6 |
| [#2907](https://github.com/software-mansion/TypeGPU/pull/2907) | huytdps13400 | +320/-34 | 8 | 08-24→10-02 | 39.5 | 11 |
| [#2746](https://github.com/software-mansion/TypeGPU/pull/2746) | Dotims | +2/-0 | 1 | 07-20→07-21 | 1.0 | 9 |
| [#2730](https://github.com/software-mansion/TypeGPU/pull/2730) | wcandillon | +157/-12 | 9 | 07-15→07-16 | 1.0 | 11 |
| [#2691](https://github.com/software-mansion/TypeGPU/pull/2691) | Aquel32 | +436/-0 | 7 | 07-03→10-30 | 119.0 | 12 |
| [#2622](https://github.com/software-mansion/TypeGPU/pull/2622) | mvanhorn | +123/-1 | 2 | 06-17→08-18 | 62.1 | 6 |
| [#2558](https://github.com/software-mansion/TypeGPU/pull/2558) | mvanhorn | +2/-2 | 2 | 05-26→05-26 | 0.3 | 2 |
| [#2549](https://github.com/software-mansion/TypeGPU/pull/2549) | Will-thom | +49/-20 | 10 | 05-25→05-27 | 2.2 | 4 |
| [#2470](https://github.com/software-mansion/TypeGPU/pull/2470) | deluksic | +271/-150 | 20 | 05-08→06-17 | 39.6 | 9 |

Union of single-PR authors (likely first-time): bercedev, ihsandeniz,
Sullyvahnn-v2, 7487, Dotims. Totals: 26/27 have ≥1 human APPROVED; 17/27 ≥2
distinct human approvers; median open time ≈ 3.0 d (same-day merges: #3142 0.2 d,
#2558 0.3 d, #3265 0.5 d, #2996 0.8 d).

## Merge method — confirmed squash, releases too

Spot-checked 11 `mergeCommit`s (#3349, #3317, #3307, #3275, #3265, #3252,
#2996, #2558, #2549, #2470, #2691): all **1 parent**, subject ends `(#NNNN)`.
`main` head commits (`gh api repos/software-mansion/TypeGPU/commits?sha=main`)
all 1-parent. Release tag `v0.12.10` → `48b26f08` "bump: typegpu 0.12.10
(+more) (#3328)", 1 parent. No merge commits or rebase-merges observed
anywhere in the sample. Releases are the automated Continuous-Releases bump
commits, tagged — not a separate merge flow.

## Reviewers and the CHANGES_REQUESTED loops

Reviewers seen: copilot-pull-request-reviewer (COMMENT, never approves),
pullfrog[bot] (COMMENT, never approves, posts "Addressed in <sha>" self-reports),
maintainer reviewers iwoplaza, aleksanderkatan, cieplypolar, reczkok, p-malecki.
Merged by: iwoplaza 24×, aleksanderkatan 1× (#2691), reczkok 1× (#2549).

Bot latency on open: copilot +2.4–9 m, pullfrog +3–34 m (#3073: 2.4 m/6.4 m;
#2933: 2.7 m/3.2 m; #3168: 5.0 m/5.1 m).

CHANGES_REQUESTED → resolved → re-approved loops (all four merged):

- #3307 Aquel32: aleksanderkatan CR 2026-11-03 "Let's wait with this a bit, we
  accidentally introduced some weird behavior" + inline snapshot mismatches
  (empty `fn fn_1` body, `oxfmt --check` failing → `test:style` red). iwoplaza
  had earlier commented "Could you also snapshot the JS behavior here? …
  change the title of the PR to match our convention". Author pushed fixes
  (`bc2f707`, `425ad000`, `1a959c7`), asked "It's ready for merge!";
  aleksanderkatan APPROVED 11-09 "Nice!", reczkok APPROVED 11-16. Merged 14 d after open.
- #3168 LEKKALAGANESH: cieplypolar CR 2026-10-09 with 5 inline `suggestion`
  blocks (`p -= k.xy * …`, `vec2f(clamp…)`, declaration:false, etc.) and the
  line "I would rather have the user handle the case where a point lies on the
  edge. Handling it here adds complexity." Author disagreed in-thread on the
  zero-angle gradient ("I left this one as is: it only triggers with an
  exactly zero angle *and* a point exactly on the x = 0 plane, and the
  reference iquilezles version behaves the same"), fixed everything else,
  switched resolve tests to inline WGSL snapshots. aleksanderkatan re-approved
  ×2; iwoplaza APPROVED 10-10; cieplypolar never re-approved; merged anyway.
- #2622 mvanhorn: iwoplaza CR 2026-06-18 "The exports only include the ESM
  export, I'd like them to export both the ESM and CJS exports, just like the
  published package". Author: "Done in f201454 — each $built$ export now
  provides explicit import (ESM) and require (CJS) conditions". APPROVED 2026-08-18.
- #2549 Will-thom: reczkok CR 2026-05-26 (no body); "should be good now"
  APPROVED 05-27; aleksanderkatan "Yep!" APPROVED.

Pushback from authors is normal and accepted with evidence (#3168 above;
#2933 huytdps13400 "Implemented without trimming in `214b4ebb`"; #2622 "Two
open threads from the Copilot reviewer on packages/unplugin-typegpu/
package.json, both I think resting on assumptions that do not hold for this
repo: …").

## What got merged — small first-time-style PRs

- #2558 mvanhorn +2/-2 "chore: remove duplicate \"to\" in two codegen
  comments" — 2-paragraph body, merged 0.3 d. Opened and merged same day after
  copilot-only review + iwoplaza APPROVED. No human changes requested.
- #2746 Dotims +2/-0 "dev: add fast-unit test scripts excluding example
  tests" — honest body explaining why the suggested project approach fails on
  Vitest 4, `Closes #1638`. Merged 1.0 d. Approved by iwoplaza, reczkok,
  aleksanderkatan.
- #3142 Abhirup0 +33/-5 "fix: support for-of over by-value array arguments" —
  classic root-cause body (`getElementType … origin: 'argument' …`) +
  regression test. `Fixes #3138`. Merged 0.2 d.
- #2996 7487 +122/-10 "fix: Validate derivative builtin signatures in
  codegen mode" — body is a red-first snippet ("This PR gives all nine
  derivative builtins the same treatment…"). `Fixes #2990`. Merged 0.8 d.
- #3085 ihsandeniz +50/-50 "chore(tseynit): rename `ident` to `indent`" —
  long before/after justification. `Closes #2974`. Merged 1.0 d.
- #3073 Sullyvahnn-v2 +58/-11 "docs: Add a copyright and Privacy Policy
  footer line" — typo'd body ("### Sumarry"), before/after screenshots;
  p-malecki approved "This is fine with us, bcs links redirect to our internal
  privacy page." Merged 3.9 d.

All six are small, single-purpose, root-cause-first, with a closer line;
none needed CHANGES_REQUESTED.

## Title convention vs observed

Declared (conventions doc): conventional prefix + Capitalized sentence; prefixes
fix/feat/chore/docs/refactor/test/perf/impr/bump; no issue number in title.
Observed across the 27: fix 16, feat 5, chore 2, docs 1, perf 1, **dev 1**
(#2746 "dev: add fast-unit test scripts…"), and **one no-prefix title**: #2470
"@typegpu/geometry Improve line rendering APIs" (merged +271/-150, 20 files,
39.6 d open). **#3168's title carries an issue reference:** "feat(@typegpu/sdf):
add torus, capped torus and hexagon SDFs (#3063)" — merged. Both contradict
the "no merged title carries one" line in the conventions doc (which sampled
different PRs).

## CONTRIBUTING.md (verbatim claims)

Fork → branch off `main` → `pnpm dev` tip → commit (Conventional Commits
"recommended") → **"Make sure all the tests pass when running `pnpm test`"** →
submit for review. Post-PR: "we will review it at as soon as possible" (sic);
explicitly asks to enable **Allow edits from maintainers**. No CLA, no AI
policy, no PR template, no required headings. Release Checklist is
maintainers-only (version bump, publish, rebase `release` branch, automd).

No `AGENTS.md`, `CLAUDE.md`, `llms.txt`, `llms-full.txt` in repo root (all 404
via contents API). `.github/` = FUNDING.yml, dependabot.yml, workflows/ only.

## Conventions doc vs this sample — confirmations

- No PR template / CLA / AI gate — confirmed at contents level.
- Bots comment-only; 26/27 needed a human APPROVED; iwoplaza is the merge gate.
- Root-cause-first body + `Closes|Fixes #N` closer + red-first/pass-count
  evidence — the accepted pattern (#2996, #3142, #3200: "198 files / 2,960
  tests passed"; #3349: "4,053 source tests, 3,562 built-package").
- AI use disclosed, not gated — #3200 oxura ("GPT-6.1 Sol" line) merged.
- Authors answer bots in-thread with SHAs ("Addressed in bc2f707" / "Added
  `tests/**/*`") and bots stop after that.
- Small typo-class PRs from single-PR authors merge fast (#2558, #2746, #3142).
- Squash-on-main; tags = Continuous Releases bumps.

## Conventions doc vs this sample — contradictions / new findings

1. **#3265 merged with zero human APPROVED** — only Copilot COMMENTED;
   iwoplaza merged 2026-10-23 after an **issue comment** "Looks good! Thanks
   for contributing Justin 🙏". The doc's "A human approval is needed" gate
   does not hold in this sample (1/27).
2. **#3168 / #2470** carry title deviations (issue ref / missing prefix) yet
   merged — the "no merged title carries one" line and strict prefix list are
   looser than observed.
3. **`dev:` prefix** exists and merges (#2746) — not in the doc's prefix list.
4. **CHANGES_REQUESTED is not a hard block** — #3168 cieplypolar CR'd and never
   re-approved; iwoplaza overrode via APPROVED and merged. Bot CHANGES_REQUESTED
   doesn't exist; only humans CR.
5. **Long tail is review latency, not size**: #2691 +436/-0 open 119 d (merged
   by aleksanderkatan); #2933 80.6 d, stalled on iwoplaza's "Could you resolve
   conflicts?"; #2622 62 d; #2907 39.5 d; #2470 39.6 d; #2964 30.3 d. Small
   PRs merge in <1 d when unblocked; big ones wait for a maintainer's
   attention, not a size cap.
6. **Maintainers pause community PRs during their own regressions**: #3307 was
   held by aleksanderkatan's "Let's wait with this a bit, we accidentally
   introduced some weird behavior".
7. Merged-by distribution skews iwoplaza (24/27) — approval ≠ merge
   necessarily on the reviewer's part, but in practice one maintainer clicks.
8. Doc's median "same-day/2 d" expectation holds only for unblocked small PRs;
   the full-sample median is ≈3.0 d, but 6/27 waited ≥14 d.

Not inspected: closed-unmerged community PRs (the doc's #3302/#3323 cases),
release-branch mechanics beyond the tag check, and Vende11s's 14 merged PRs
(excluded as org work per bio). Do not generalize beyond the 27 PRs above.
