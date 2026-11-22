# pmndrs/koota merged community PRs — raw evidence (2026-11-22)

Raw mining of merged, non-org-member, non-bot PRs in `pmndrs/koota`. No repo
files were edited during mining; all data came from read-only `gh` calls.
Companion to `docs/koota-pr-conventions.md`. Our own rules live in
`docs/process.md`. Every count below has a command or a PR number attached;
anything not proven says so.

## Sources — exact commands

```
gh api repos/pmndrs/koota --jq '{default_branch, license:.license.spdx_id, stargazers_count, pushed_at}'
gh api -paginate "search/issues?q=repo:pmndrs/koota+is:pr+is:merged&per_page=100&page=N"    # N=1..3 → 236 merged
gh api -paginate "search/issues?q=repo:pmndrs/koota+is:pr+is:merged+author-association:CONTRIBUTOR&per_page=100&page=1"
gh api -paginate "search/issues?q=repo:pmndrs/koota+is:pr+is:merged+author-association:NONE&per_page=100&page=1"
gh pr view <n> --repo pmndrs/koota --json number,title,author,authorAssociation,createdAt,mergedAt,body,baseRefName,url
gh api repos/pmndrs/koota/issues/<n>/comments          # issue comments
gh api repos/pmndrs/koota/pulls/<n>/comments          # inline review comments
gh api repos/pmndrs/koota/pulls/<n>/reviews           # APPROVED / COMMENTED state
gh api repos/pmndrs/koota/issues/<n>/timeline --paginate --jq '[.[]|select(.event=="closed")|.actor.login]|last'
gh api repos/pmndrs/koota/commits/<merge_commit_sha> --jq '.parents|length'
gh pr checks 308 --repo pmndrs/koota
gh pr checks 299 --repo pmndrs/koota
gh api repos/pmndrs/koota/contents/package.json --jq .content | base64 -d
gh api repos/pmndrs/koota/issues/324                   # our target issue
```

Raw captures: `/tmp/koota_merged_big.json` (236 merged), `/tmp/koota_community.txt`
(30 community rows, pipe-delimited), `/tmp/koota_prs_detail.jsonl` (full bodies),
`/tmp/koota_reviews.jsonl`, `/tmp/koota_comments.jsonl` (TAB-delimited,
`NUMBER TAB INLINE|ISSUE TAB <json> TAB INLINE|ISSUE TAB <json>`),
`/tmp/koota_unmerged.tsv` (27 closed-unmerged), `/tmp/koota_actors.txt`,
`/tmp/koota_parents.txt`.

## Scope and judgment calls

- 236 merged PRs in the search result; 30 are community. Community = author
  `authorAssociation` of `NONE` or `CONTRIBUTOR`; `MEMBER`, `OWNER`,
  `COLLABORATOR` and bots excluded. Split: 5 `NONE`, 25 `CONTRIBUTOR`.
  Source: `/tmp/koota_community.txt`, `/tmp/assoc.json`.
- `iwoplaza` is `CONTRIBUTOR` by the API yet is a known pmndrs maintainer. Four
  merges (#152, #33, #34, #32) are included by the literal rule and flagged here
  as likely maintainer work. Excluding them changes no headline finding.
- `krispya` and `stephencorwin` are `MEMBER`; `ospira` and `jerzakm` are
  `COLLABORATOR`. Those PRs are not in the 30.
- Default branch is `main` (stale: last push to that tip 2026-08-25); PR base
  moved from `main` to `canary` at #251. #308's `baseRefName` is `canary`.
  `gh api repos/pmndrs/koota` reports `pushed_at` 2026-11-19, so the repo is
  active on `canary`, not on `main`.
- ISC license, 773 stars. No `CONTRIBUTING.md`, no PR template, no Code of
  Conduct, no `SECURITY.md`, no CLA check found. `AGENTS.md` and `skills/koota`
  are present in the repo.

## Per-PR table (all 30, newest first)

Years: #308–#243 are 2026; #208–#32 are 2025; #21–#8 are 2024. `reviews` is the
count of review objects returned by `pulls/<n>/reviews`, not comment count.

| PR | author → merge actor | assoc | created→merged | open d | reviews | title | body shape | closer |
|---|---|---|---|---|---|---|---|---|
| [#308](https://github.com/pmndrs/koota/pull/308) | oyobbeb → krispya | NONE | 10/29→11/06 | 8.43 | 0 | Test that onQueryAdd sees trait data | prose + repro snippet | Refs #248 |
| [#299](https://github.com/pmndrs/koota/pull/299) | MaxFreedomPollard → ospira | NONE | 10/23→10/28 | 5.01 | 0 | 🐛 core: fix tracking queries throwing after world.reset() | prose + repro snippet | — |
| [#284](https://github.com/pmndrs/koota/pull/284) | MaxFreedomPollard → ospira | NONE | 09/15→10/28 | 43.04 | 0 | Finish the destroy cascade when a subscriber destroys an entity | `### The problem / cause / fix` | — |
| [#281](https://github.com/pmndrs/koota/pull/281) | MaxFreedomPollard → krispya | NONE | 09/07→09/08 | 0.80 | 0 | 🐛 core: fix query hash collisions from the shared sort buffer | `### problem / cause / fix / verification` | — |
| [#251](https://github.com/pmndrs/koota/pull/251) | michealparks → krispya | NONE | 04/07→09/04 | 149.15 | 0 | feat: Add Svelte package | 3 short paragraphs | — |
| [#269](https://github.com/pmndrs/koota/pull/269) | EduardF1 → krispya | CONTRIBUTOR | 07/27→08/04 | 8.07 | 0 | docs: fix change-detection typo | 1 line | — |
| [#250](https://github.com/pmndrs/koota/pull/250) | jkb0o → krispya | CONTRIBUTOR | 03/24→04/09 | 16.05 | 0 | prevent spurious useTrait re-render on mount | `### The problem` + repro | — |
| [#243](https://github.com/pmndrs/koota/pull/243) | zergui → krispya | CONTRIBUTOR | 02/27→03/04 | 5.49 | 0 | 📝 fix misnamed defineQuery | prose | — |
| [#208](https://github.com/pmndrs/koota/pull/208) | mdirolf → krispya | CONTRIBUTOR | 12/28→12/30 | 1.25 | 0 | benches -> examples in pnpm-workspace.yaml | 1 line | — |
| [#189](https://github.com/pmndrs/koota/pull/189) | mdirolf → krispya | CONTRIBUTOR | 12/10→12/12 | 2.06 | 0 | useTrait should return undefined when the target entity becomes undefined | closer only | Fixes #188 |
| [#182](https://github.com/pmndrs/koota/pull/182) | pomle → krispya | CONTRIBUTOR | 12/01→12/01 | 0.01 | 0 | Fix typo in cleanup function return statement | prose | — |
| [#181](https://github.com/pmndrs/koota/pull/181) | pomle → krispya | CONTRIBUTOR | 12/01→12/01 | 0.01 | 0 | Remove `world` arg from destroyAllShips function in readme | prose | — |
| [#158](https://github.com/pmndrs/koota/pull/158) | borghiste → krispya | CONTRIBUTOR | 08/21→08/21 | 0.08 | 0 | docs: fix typo in readme file | prose | — |
| [#152](https://github.com/pmndrs/koota/pull/152) | iwoplaza → krispya | CONTRIBUTOR | 08/10→08/10 | 0.04 | 0 | fix: Tag trait inference | `### The problem` + `### Changes` | — |
| [#149](https://github.com/pmndrs/koota/pull/149) | r04423 → krispya | CONTRIBUTOR | 08/02→08/02 | 0.45 | 1 | fix: update setChanged logic to correctly populate changedMask | prose + 2 bullets | — |
| [#144](https://github.com/pmndrs/koota/pull/144) | r04423 → krispya | CONTRIBUTOR | 07/23→08/01 | 9.57 | 1 | refactor: remove entity cleanup from World.destroy() | 2 numbered bullets | — |
| [#142](https://github.com/pmndrs/koota/pull/142) | Cosmitar → krispya | CONTRIBUTOR | 07/20→07/20 | 0.27 | 0 | fix typo into README | 1 line | — |
| [#117](https://github.com/pmndrs/koota/pull/117) | r04423 → krispya | CONTRIBUTOR | 05/27→05/27 | 0.13 | 0 | Reset bit masks after executing tracking queries | prose | — |
| [#116](https://github.com/pmndrs/koota/pull/116) | r04423 → krispya | CONTRIBUTOR | 05/25→05/27 | 2.27 | 0 | fix: only update a Changed query when the tracked trait is changed | prose | — |
| [#111](https://github.com/pmndrs/koota/pull/111) | wrangelvid → krispya | CONTRIBUTOR | 05/09→05/19 | 10.53 | 0 | fix: ensure entities are only destroyed when present | prose | — |
| [#112](https://github.com/pmndrs/koota/pull/112) | pietdaniel → krispya | CONTRIBUTOR | 05/11→05/11 | 0.16 | 0 | Fix typos in README (no queryable → not queryable, enttiy → entity) | 1 line | — |
| [#109](https://github.com/pmndrs/koota/pull/109) | thejustinwalsh → krispya | CONTRIBUTOR | 05/02→05/05 | 3.41 | 0 | fix: emit "use strict" everywhere to thwart bad bundlers | prose + snippet | — |
| [#99](https://github.com/pmndrs/koota/pull/99) | itsdouges → krispya | CONTRIBUTOR | 04/24→04/25 | 0.68 | 0 | Add failing test case for use query result | 1 line | — |
| [#33](https://github.com/pmndrs/koota/pull/33) | iwoplaza → krispya | CONTRIBUTOR | 01/01→01/02 | 0.20 | 0 | 🐛 core: `entity.get` always returns `undefined` for missing trait. | `### The problem` + `### Changes` | — |
| [#34](https://github.com/pmndrs/koota/pull/34) | iwoplaza → krispya | CONTRIBUTOR | 01/01→01/02 | 0.17 | 0 | 🏷️ core: wildcard string typed as `'*'` | prose | — |
| [#32](https://github.com/pmndrs/koota/pull/32) | iwoplaza → krispya | CONTRIBUTOR | 01/01→01/01 | 0.05 | 0 | fix: Wildcard relation is a valid RelationTarget. | prose | — |
| [#21](https://github.com/pmndrs/koota/pull/21) | Ctrlmonster → krispya | CONTRIBUTOR | 11/28→11/29 | 0.40 | 0 | 🐛 react: fix useTrait re-render issue with effects | prose | — |
| [#14](https://github.com/pmndrs/koota/pull/14) | aykutkardas → krispya | CONTRIBUTOR | 10/29→11/03 | 5.21 | 0 | fix: typo | prose | — |
| [#9](https://github.com/pmndrs/koota/pull/9) | Ctrlmonster → krispya | CONTRIBUTOR | 10/23→10/23 | 0.03 | 0 | Added starter-project link to readme | 1 line | — |
| [#8](https://github.com/pmndrs/koota/pull/8) | nordowl → krispya | CONTRIBUTOR | 10/23→10/23 | 0.31 | 0 | Fix typos in README | empty | — |

## Merge method — 18 true merges, 12 squashes (verified)

`gh api repos/pmndrs/koota/commits/<sha> --jq '.parents|length'` on all 30
`merge_commit_sha` values. Full result in `/tmp/koota_parents.txt`.

- 2 parents (true merge): #8, #9, #14, #21, #32, #33, #34, #99, #109, #111,
  #112, #116, #117, #142, #144, #149, #152, #158 — 18 PRs.
- 1 parent (squash): #181, #182, #189, #208, #243, #250, #251, #269, #281,
  #284, #299, #308 — 12 PRs.
- Boundary sits between #158 and #181. Earlier notes claiming a 17/13 split or
  a boundary at #251/#189 were stale; the parent counts above supersede them.

## Reviews — zero APPROVED across 30 merges

`gh api repos/pmndrs/koota/pulls/<n>/reviews` for all 30. Exactly two review
objects exist in the whole sample:

- #149 r04423 `COMMENTED`, body "This test was previously failing" (inline).
- #144 r04423 `COMMENTED`, body "This currently throws" (inline).

Both are self-reviews by the PR author. No maintainer submitted a review object
of any state. All substantive discussion is in issue comments
(`gh api repos/pmndrs/koota/issues/<n>/comments`), not the reviews API. Merge
actors from the `closed` timeline events: `krispya` 28/30, `ospira` 2/30
(#299, #284). `/tmp/koota_actors.txt`.

## Titles

Distribution over the 30 merged titles: no prefix 13, emoji/other 6, `fix:` 7,
`docs:` 2, `feat:` 1, `refactor:` 1.

- Conventional prefixes are a minority and appear mostly on older or bugfix
  PRs: #299 `🐛 core: fix tracking queries …`, #281 `🐛 core: fix query hash
  collisions …`, #152 `fix: Tag trait inference`, #116 `fix: only update a
  Changed query …`, #109 `fix: emit "use strict" everywhere …`, #32 `fix:
  Wildcard relation …`, #269 `docs: fix change-detection typo`, #158 `docs: fix
  typo in readme file`, #251 `feat: Add Svelte package`, #144 `refactor: remove
  entity cleanup …`, #14 `fix: typo`.
- Recent maintainer-adjacent titles are plain imperative sentence case with no
  prefix: #308 `Test that onQueryAdd sees trait data`, #284 `Finish the
  destroy cascade when a subscriber destroys an entity`, #250 `prevent
  spurious useTrait re-render on mount`, #189 `useTrait should return
  undefined when the target entity becomes undefined`.
- Emoji prefixes cluster in core fixes: 🐛 (#299, #281, #33, #21), 📝 (#243),
  🏷️ (#34).

## Latency

Computed from `createdAt` to `mergedAt` in `/tmp/koota_community.txt`:

- Median 0.74 d; min 0.01 d (#181 and #182); max 149.15 d (#251).
- ≥14 d: 3/30 — #251 149.15 d, #284 43.04 d, #250 16.05 d.
- ≥30 d: 2/30 — #251, #284.
- The long tail is maintainer latency and rebase churn, not size: #251 sat
  while the maintainer thought about docs and a release; #284 needed a rebase
  onto `canary` before ospira merged it.

## Closers

Regex `(?im)^(fixes|closes|refs) #\d+` over the 30 bodies finds exactly two:

- #189 `Fixes #188` as the entire body.
- #308 `Refs #248` as the first line.

28/30 have no closer line at all. There is no required heading set and no
template; body length runs from 0 lines (#8) to 48 lines (#284). `Fixes` and
`Refs` both occur; `Closes` does not appear in any merged body (it does appear
in closed-unmerged #260, #301).

## CI and scripts

- `gh pr checks 308 --repo pmndrs/koota` → one check, `test`, `pass`, 52 s.
  `gh pr checks 299` and `gh pr checks 367` → same single `test` check.
  Fork PRs do get CI here; no `action_required` gate was observed.
- CI source `.github/workflows/pr-checks.yml`: Node 24,
  `pnpm install --frozen-lockfile`, `pnpm test`, `pnpm test:build`.
  Other workflows: `canary.yml`, `docs.yml`.
- Root `package.json` scripts, verbatim from
  `gh api repos/pmndrs/koota/contents/package.json`:

```
test        pnpm -r --filter=!koota test
test:build  pnpm build && pnpm -F koota generate-tests && pnpm -F koota test run
build       pnpm -F koota build
lint        oxlint .
format      prettier --config .config/prettier/base.json --ignore-path .config/prettier/prettierignore --write .
typecheck   pnpm -r --filter './packages/*' --filter '!./packages/publish' exec tsc --noEmit
bench       pnpm --filter @koota/benches exec labs
examples    tsx ./scripts/examples.ts
release     pnpm test:build && pnpm -F koota publish
```

- `engines`: node `>=24.11.0`, pnpm `>=11.0.0`.
- No CLA check, no lint check, no typecheck check in `gh pr checks`; `lint`
  and `typecheck` exist as scripts but are not gating checks on the PRs sampled.

## Body examples (verbatim excerpts)

Strongest root-cause-first examples:

- **#281** (36 lines) opens "Two queries that differ only in the traits listed
  *before* a relation filter end up with the same hash", then `### The problem`
  with a repro, `### The cause` naming `createQueryHash` and `sortBuf`, `### The
  fix`, `### Verification`. Verification excerpt: "`pnpm -F @koota/core test
  run` with the new test and without the source change fails on `expected [ 2 ]
  to deeply equal [ 3 ]`. With the source change the core suite is 136 passed,
  1 expected fail, 8 files, and the whole `pnpm test` run is green across
  `@koota/collections` (23), `@koota/core` (136) and `@koota/react` (36)."
- **#284** (48 lines) uses `### The problem`, `### The cause`, `### The fix`.
  Names `destroyEntity` in `packages/core/src/entity/entity.ts`, cites the two
  existing subscriber tests at `packages/core/tests/lifecycle.test.ts:324` and
  `:348`, and includes two repro snippets.
- **#299** (20 lines) gives the `world.reset()` repro, names the fix as "the
  same loop `ensureWorldRegistered` uses", then discloses a verification gap
  verbatim: "I couldn't install the workspace (no npm registry access here), so
  vitest, tsc, oxlint and prettier were not run. I ran the `@koota/core` test
  files on Node 22 with type stripping and a small vitest-compatible shim:
  without the fix the new test throws the error above, and with it all 223 core
  tests pass." Ends with "🤖 Generated with
  [Claude Code](https://claude.com/claude-code)".
- **#33** (21 lines) uses `### The problem` + `### Changes` and lists the four
  pre-change outcomes for a missing trait, ending with "An explicit `| undefined`
  added to the `.get` method signature, as discussed on Discord."
- **#308** (14 lines) is `Refs #248`, a repro snippet, the causal chain since
  #285, and a statement of what the new test covers. Closes with "#248 can
  probably be closed once the next release ships."
- **#251** (7 lines) is the opposite extreme: three short paragraphs, no
  headings, no evidence, merged after 149 days.

## Verbatim comments (issue comments unless marked inline)

- #308 krispya: "Thank you! Regression tests are better late than never."
- #284 MaxFreedomPollard: "Rebased onto the current canary, since the branch
  was still on the history from before canary was rebased. The fix itself is
  unchanged. destroyEntity on canary still clears the shared queue when it is
  re-entered, and the new tests fail there without this change. CI is green."
- #284 ospira: "I also ran a bench against some other potential solutions and
  confirmed your approach was best. … Will merge soon." and "I encourage you to
  join the Discord!"
- #281 krispya: "Thanks this a helpful bug you found! I think there might be a
  simpler solution 🤔. I'm going to ponder it for a day." Later: "I did some
  slight tweaks and moved this to canary which will soon become the new main."
- #251 krispya: "This looks great! I am going to take some time to think about
  the best way to roll this out with docs, expect something next week." Then
  after hanneswidrig asked "Is there anything holding back this PR?": "No, I
  just got preoccupied and forgot to get back to this." Then: "@michealparks I
  had the agent take a look and fixed some issues it found."
- #269 EduardF1: "Redone in a2961c8 with LF line endings — the previous push had
  rewritten both files to CRLF, which is why the diff was 1266 changed lines
  instead of one."
- #109 krispya: "Could you add a comment on this tsup setting explaining why it
  exists? It is okay for it to be long-winded, having documentation in the code
  will make Koota easier to maintain in the future."
- #152 krispya, after misreading the repro: "Oh I completely misunderstood that
  this is about the tag type. Not looking good for my reading comprehension!"
  then "Looks good, thanks for the type simplifications."
- #33 krispya: "I agree this behavior should be consistent and I am not too
  worried about loosing performance on the entity methods at the moment. It's
  more important to have everything work correctly then optimizations can be
  reintroduced."
- #34 krispya: "We can merge this in for now. There is actually a plan to allow
  naming entities …"
- #189 krispya: "Thanks for this. It made me realize I need to do the same for
  useTag and useHas."
- inline, #149 r04423: "This test was previously failing"; #144 r04423: "This
  currently throws".

## AI contribution evidence

No formal policy found: no CONTRIBUTING.md, no PR template, no CLA, no AI
rule in `.github/`. Observed behavior:

- #299 merged with a Claude Code badge and an honest statement that vitest,
  tsc, oxlint and prettier could not run in the contributor's environment.
- #251 maintainer comment: "I had the agent take a look and fixed some issues
  it found."
- README line 11 ships an official AI agent skill (`skills/koota`), so agent
  use is endorsed by the project, not merely tolerated.
- #262 was self-closed by its author after "Multiple maintainers across the
  OSS ecosystem have flagged my recent typo-sweep PRs as AI-generated spam" —
  the objection was to low-value typo sweeps, not to AI as such. This is a
  closed-unmerged PR, not a merged one.

## Closed-unmerged PRs (verbatim close reasons)

From `gh api repos/pmndrs/koota/issues/<n>/comments` on `/tmp/koota_unmerged.tsv`
(27 closed-unmerged PRs):

- **#260** "🐛 fix relations in `Or` and `Not` query modifiers" by ospira,
  `Closes #259`, closed with the only comment "Closed in favor of
  https://github.com/pmndrs/koota/pull/265". #265 is the same title, body
  "Merge into canary rather than main", merged to `canary` 2026-05-09 3 minutes
  after opening. This is the closest precedent to our #324 fix: a correct core
  Or/Not fix landed only after being retargeted from `main` to `canary`.
- **#267** "docs: fix change-detection typo" by EduardF1. krispya: "Spelling
  mistakes are how you know I hand wrote it! :p I just need to remove the
  unrelated changes and this is good to merge." Author: "Closing this PR to
  open a clean replacement () without the unrelated package-lock and pnpm-lock
  changes, as requested." → replaced by merged #269.
- **#262** "docs: fix 'a changed has occured' …" by SAY-5, self-closed:
  "Closing — typo-only PR. Multiple maintainers across the OSS ecosystem have
  flagged my recent typo-sweep PRs as AI-generated spam … Apologies for the
  noise."
- **#301** "🐛 (react): Keep useTarget on a remaining target after a removal"
  by RaphaelFakhri, `Fixes #300`. Red-first body: "It fails without the change
  (`expected undefined to be 1`)". Rebase comment: "The new test still fails on
  `canary` without the change (`expected undefined to be 2049`)". krispya:
  "Thanks for the repro here. Fixed by https://github.com/pmndrs/koota/pull/344
  which addressed the core issue." #344, by krispya, merged 2026-11-06.
- **#155** "fix: Ensure Changed-only queries do not pick up changes from
  unrelated traits" by r04423 (no comments), open 2025-08-10 → closed
  2026-02-08, never merged.

## Our target: issue #324

`gh api repos/pmndrs/koota/issues/324`: OPEN, 0 comments, opened 2026-11-03
07:40:01Z by `ethan-huo`. Title: "`Or(A, B)` only matches entities that have
both when A and B were registered in different bitmask generations". Body
names `checkQuery` in `packages/core/src/query/utils/check-query.ts`, the
per-generation line `if (or !== 0 && (entityMask & or) === 0) return false;`,
`checkQueryTracking`, and gives a 40-trait repro plus a suggested
`hasOr`/`orMatched` loop fix. No maintainer decision is recorded on the issue,
so treat the issue as a confirmed bug report, not as an approved design.
