# software-mansion org — outside-contributor PR-lane ranking, raw evidence (2026-11-18)

Read-only GitHub research via `gh` CLI. No clone, fork, commit, push, PR, or comment.
Companion to the owner's OSS-target campaign. Every numeric claim below is reproducible
from the `gh api` calls named in Method.

## Method (and the three-pass classification that changed the answer)

1. Repo metadata: `gh api repos/software-mansion/<repo>`; labels:
   `gh api repos/software-mansion/<repo>/labels?per_page=100`; org roster:
   `gh api orgs/software-mansion/members?per_page=100` (52 public logins).
2. Closed PRs: `gh api 'repos/software-mansion/<repo>/pulls?state=closed&sort=updated&direction=desc&per_page=100'`,
   as specified. Sort is by `updated`, then re-sorted by actual `merged_at` in analysis.
   Open PRs and open issues: same shape with `state=open` (issue endpoint filtered on
   absence of `pull_request`; pages 1–2 for scarb and cairols, which exceed 100).
3. Reviews and merge method: `gh api repos/<repo>/pulls/<n>/reviews` and
   `gh api repos/<repo>/commits/<merge_commit_sha>` per candidate PR. Merge method from
   parent count: 2 parents = merge commit; 1 parent + `(#n)` in message = squash;
   1 parent without `(#n)` = rebase/fast-forward (pathfinder's native commits).
   `merged_by` is NULL in the list endpoint — re-fetched per PR via
   `gh api repos/<repo>/pulls/<n>` (this is what exposed self-merges).

**Pass 1 — association filter.** Community = `user.type == User`, login not `[bot]`,
not in the public org roster, `author_association ∉ {OWNER, MEMBER, COLLABORATOR}`.
**Pass 2 — company field.** `gh api users/<login>` excluded seven logins whose
`company` says Software Mansion / @software-mansion: `DelevoXDG, franciszekjob,
halskiszymon, mat-hek, p-malecki, piotmag769, srzeszut`.
**Pass 3 — self-merge test.** A PR whose `merged_by == author` means the author held
write access (clicked merge, or enabled auto-merge). Those authors are maintainer-side
even when GitHub reports `CONTRIBUTOR`. This pass is decisive: it removes most of the
apparent "outside" volume in cairo-profiler, cairo-debugger, cairo-lint, pathfinder,
scarb and starknet-jvm. `tom-ehh` in legion/legion_web is core by content alone
(releases, MCP implementation, 'migrate to software-mansion links').

Every ranking below uses Pass 3. Where a repo still looks receptive, the PRs that
survive are named individually in its section.

**Unknowns, stated up front:** the 52-login public org roster omits some maintainers
(`dimamik`, `piotmag769`, `ddoktorski` etc. are COLLABORATOR reviewers with SWM
company fields or write access); private/contractor affiliation is not visible via
public API. `author_association: CONTRIBUTOR` is therefore only a weak signal on its
own. `merged` ordering by `updated` can miss a merge made to an old, un-updated PR —
no repo here shows a plausible straggler. Approval review bodies were not scored for
tone. CI status at merge time is not reconstructable (post-merge snapshot only).

## Verdict — ranked shortlist (top 3)

1. **live-debugger** — the only repo in the set with a clean, recent, repeatable
   outside-PR path: 9/9 community PRs in the top 15 were written by genuine outsiders
   and merged by maintainers (never self-merged), latest 2026-11-10, all 9 with a
   human approval, no Copilot-only merges, 0 open PRs. `CONTRIBUTING.md` explicitly
   welcomes contributions. Price: median 124h (~5 days), not hours, and the 16 open
   issues are mostly research/feature work, not tiny docs.
2. **scarb** — best supply of starter work: 5 `good first issue` + 9 `help wanted`,
   137 open issues, 2 open PRs, CONTRIBUTING.md says "open for contributions", and
   the most recent genuine outside PR merged 2026-11-10 in 124h with two human
   approvals (`#3309`, RaphaelFakhri). Price: only 4 genuine outside PRs in 100
   closed; median across them 387h because CI-infrastructure PRs sat for weeks.
3. **starknet-jvm** — recent genuine outside fix `#645` merged 2026-11-12 in 174h
   by a maintainer, 14/14 human approvals in the sample, PR template + CODEOWNERS,
   2 open PRs and several 5–8-day-old mechanical issues (`#648`, `#652`, `#641`).
   Price: 10/14 sample PRs are self-merged by write-access maintainers, so the
   outside lane is real but narrow.

Runners-up: **popcorn** (fastest single outside merge, 0.1h on #854, but no starter
labels and 11 open PRs); **pathfinder** (0 open PRs, fresh docs issues, but 14/15
sample PRs self-merged by core); **cairo-profiler** (0 open PRs, docs PR #268 merged
in 129h, last outside merge 2026-09-07, no starter labels); **starknet.py** (2 GFI,
0 open PRs, but last outside merge 2026-09-25). Do not start with **voyager** (0
community merges in 100 closed, 0 open issues, 14 open PRs), **legion/legion_web**
(every PR from one core dev, 0 open issues), **cairo-lint** (7/7 self-merged), or
**starknet.swift** (last genuine outside merge 2025-09-26).

## Cross-repo summary

| Repo | Last merge (any) | Last strict outside merge | Strict outside / top15 | Median h | Open issues (GFI/HW) | Open PRs | Gate |
|---|---|---|---|---|---|---|---|
| [voyager](https://github.com/software-mansion/voyager) | 2026-11-18 | none | 0/15 | — | 0 (0/0) | 14 | none |
| [popcorn](https://github.com/software-mansion/popcorn) | 2026-11-18 | 2026-10-13 | 2/15 | 35.5 | 29 (0/0) | 11 | none |
| [legion](https://github.com/software-mansion/legion) | 2026-11-17 | 2026-11-17 | 8/15 | 27.5 | 0 (0/0) | 2 | none |
| [legion_web](https://github.com/software-mansion/legion_web) | 2026-11-04 | 2026-10-05 | 6/15 | 132.8 | 0 (0/0) | 0 | none |
| [live-debugger](https://github.com/software-mansion/live-debugger) | 2026-11-10 | 2026-11-10 | 9/15 | 124.1 | 16 (0/0) | 0 | CONTRIB |
| [scarb](https://github.com/software-mansion/scarb) | 2026-11-18 | 2026-11-10 | 4/15 | 386.9 | 137 (5/9) | 2 | CONTRIB+labels(5/9) |
| [cairo-lint](https://github.com/software-mansion/cairo-lint) | 2026-11-09 | none | 0/15 | — | 32 (2/0) | 9 | CONTRIB+labels(2/0) |
| [cairols](https://github.com/software-mansion/cairols) | 2026-11-17 | 2026-11-13 | 3/15 | 1337.3 | 113 (0/5) | 2 | CONTRIB+labels(0/5) |
| [cairo-profiler](https://github.com/software-mansion/cairo-profiler) | 2026-11-12 | 2026-09-07 | 2/15 | 64.5 | 22 (0/0) | 0 | PR-TPL |
| [cairo-debugger](https://github.com/software-mansion/cairo-debugger) | 2026-11-12 | 2026-02-12 | 3/15 | 131.1 | 23 (0/0) | 2 | none |
| [pathfinder](https://github.com/software-mansion/pathfinder) | 2026-11-12 | 2026-09-09 | 1/15 | 177.7 | 23 (0/0) | 0 | CONTRIB+PR-TPL |
| [smelter](https://github.com/software-mansion/smelter) | 2026-11-17 | 2026-11-09 | 2/15 | 334.8 | 30 (0/0) | 16 | none |
| [starknet.py](https://github.com/software-mansion/starknet.py) | 2026-11-16 | 2026-09-25 | 1/15 | 22.5 | 16 (2/0) | 0 | CONTRIB+PR-TPL+labels(2/0) |
| [starknet.swift](https://github.com/software-mansion/starknet.swift) | 2026-11-16 | 2025-09-26 | 7/15 | 62.8 | 17 (2/0) | 0 | PR-TPL+labels(2/0) |
| [starknet-jvm](https://github.com/software-mansion/starknet-jvm) | 2026-11-16 | 2026-11-12 | 4/15 | 144.2 | 17 (0/0) | 2 | PR-TPL |

Caveat on the "Strict outside" column: the self-merge test is necessary but not
sufficient. `legion`/`legion_web`'s 8/15 and 6/15 are **entirely `tom-ehh`** (core by
PR content), so treat as 0 in practice. Likewise `cairols` 3/15 is two core
contributors plus one genuine outsider (`zakazaka95#1392`); `cairo-profiler` 2/15
is one core contributor plus one docs outsider (`zakazaka95#268`);
`cairo-debugger` 3/15 is all core; `starknet-jvm` 4/15 includes two write-access
core contributors. The top-3 verdict uses the hand-checked genuine-PR lists in the
per-repo tables, not this column alone.

## Per-repo raw evidence

The tables list up to 15 most recently merged community-classified PRs (Pass 2 set),
with the Pass 3 self-merge flag in the Merger column.

#### voyager

- Last merged PR (any author): `2026-11-18T10:29:57Z` · last non-staff, non-self-merged PR: `None` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **0**; strict outside PRs in the top 15: **0/15**; their median open→merge: **Noneh**
- Open issues: **0** (GFI **0** / help wanted **0**) · open PRs: **14** · unclaimed small-diff candidates: **0**
- Review bots seen: none · merge methods: `{}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|

#### popcorn

- Last merged PR (any author): `2026-11-18T10:46:33Z` · last non-staff, non-self-merged PR: `2026-10-13` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **2**; strict outside PRs in the top 15: **2/15**; their median open→merge: **35.5h**
- Open issues: **29** (GFI **0** / help wanted **0**) · open PRs: **11** · unclaimed small-diff candidates: **8**
- Review bots seen: none · merge methods: `{'squash': 2}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#854](https://github.com/software-mansion/popcorn/pull/854) | ixf | 2026-10-13 | 0.1h | jgonet | — | — | squash | plugin: fix otp/ URL in dev |
| [#834](https://github.com/software-mansion/popcorn/pull/834) | RobinBoers | 2026-10-09 | 70.9h | mat-hek | mat-hek | — | squash | Pass along `keep` option for treeshaker via `cook` |

#### legion

- Last merged PR (any author): `2026-11-17T14:14:08Z` · last non-staff, non-self-merged PR: `2026-11-17` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **33**; strict outside PRs in the top 15: **8/15**; their median open→merge: **27.5h**
- Open issues: **0** (GFI **0** / help wanted **0**) · open PRs: **2** · unclaimed small-diff candidates: **0**
- Review bots seen: copilot-pull-request-reviewer[bot] · merge methods: `{'squash': 15}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#63](https://github.com/software-mansion/legion/pull/63) | tom-ehh | 2026-11-17 | 1152.1h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Add native observability support |
| [#61](https://github.com/software-mansion/legion/pull/61) | tom-ehh | 2026-10-01 | 46.4h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Add entry point step to install skill |
| [#60](https://github.com/software-mansion/legion/pull/60) | tom-ehh | 2026-09-30 | 44.0h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Add progressive tool disclosure |
| [#46](https://github.com/software-mansion/legion/pull/46) | tom-ehh | 2026-09-30 | 333.1h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Add baseline MCP implementation |
| [#62](https://github.com/software-mansion/legion/pull/62) | tom-ehh | 2026-09-29 | 0.7h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Fix sub-agent descriptions in releases |
| [#51](https://github.com/software-mansion/legion/pull/51) | tom-ehh | 2026-09-29 | 118.5h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Add max_eval metering to RateLimiter |
| [#56](https://github.com/software-mansion/legion/pull/56) | tom-ehh | 2026-09-25 | 25.9h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Release v0.5.1 |
| [#55](https://github.com/software-mansion/legion/pull/55) | tom-ehh | 2026-09-25 | 26.3h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Correct automatic Recovery rate limit handling |
| [#54](https://github.com/software-mansion/legion/pull/54) | tom-ehh | 2026-09-25 | 27.3h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Add message ref to usage data |
| [#53](https://github.com/software-mansion/legion/pull/53) | tom-ehh | 2026-09-25 | 27.6h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Add guide about using legion with local llms |
| [#50](https://github.com/software-mansion/legion/pull/50) | tom-ehh | 2026-09-24 | 134.3h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Fix Lua sandbox crash on Erlang allowed modules |
| [#48](https://github.com/software-mansion/legion/pull/48) | tom-ehh | 2026-09-18 | 14.2h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Migrate to software-mansion links |
| [#47](https://github.com/software-mansion/legion/pull/47) | tom-ehh | 2026-09-16 | 0.9h | tom-ehh (self) | dimamik | — | squash | Silence test chatter |
| [#45](https://github.com/software-mansion/legion/pull/45) | tom-ehh | 2026-09-16 | 13.9h | tom-ehh (self) | dimamik | — | squash | Add :crypto to extra_applications |
| [#44](https://github.com/software-mansion/legion/pull/44) | tom-ehh | 2026-09-15 | 0.0h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Make Lua sandbox bridge also ignore description/1 |

#### legion_web

- Last merged PR (any author): `2026-11-04T14:02:33Z` · last non-staff, non-self-merged PR: `2026-10-05` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **14**; strict outside PRs in the top 15: **6/15**; their median open→merge: **132.8h**
- Open issues: **0** (GFI **0** / help wanted **0**) · open PRs: **0** · unclaimed small-diff candidates: **0**
- Review bots seen: copilot-pull-request-reviewer[bot] · merge methods: `{'squash': 14}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#21](https://github.com/software-mansion/legion_web/pull/21) | tom-ehh | 2026-10-05 | 267.2h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Release v0.5.1 |
| [#22](https://github.com/software-mansion/legion_web/pull/22) | tom-ehh | 2026-09-24 | 0.3h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Remove redundant timestamp from usage hover card |
| [#20](https://github.com/software-mansion/legion_web/pull/20) | tom-ehh | 2026-09-17 | 0.1h | tom-ehh (self) | — | copilot-pull-request-reviewer[bot] | squash | Migrate to software-mansion links |
| [#19](https://github.com/software-mansion/legion_web/pull/19) | tom-ehh | 2026-09-14 | 174.0h | dimamik | dimamik | — | squash | Move usage summary inline |
| [#18](https://github.com/software-mansion/legion_web/pull/18) | tom-ehh | 2026-09-02 | 1.3h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Add identity display in dashboard |
| [#15](https://github.com/software-mansion/legion_web/pull/15) | tom-ehh | 2026-09-01 | 91.7h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Note that cost shown in usage is estimated |
| [#10](https://github.com/software-mansion/legion_web/pull/10) | tom-ehh | 2026-08-27 | 48.1h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Add usage capture and display |
| [#7](https://github.com/software-mansion/legion_web/pull/7) | tom-ehh | 2026-08-27 | 50.9h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Extend syntax highlighting |
| [#11](https://github.com/software-mansion/legion_web/pull/11) | tom-ehh | 2026-08-27 | 44.6h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Fix phantom horizontal scroll |
| [#8](https://github.com/software-mansion/legion_web/pull/8) | tom-ehh | 2026-08-26 | 28.5h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Fix test incompatibility |
| [#6](https://github.com/software-mansion/legion_web/pull/6) | tom-ehh | 2026-08-13 | 22.4h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Add pagination to agent_list |
| [#3](https://github.com/software-mansion/legion_web/pull/3) | tom-ehh | 2026-08-12 | 719.7h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Add configurable sources for tracking agents |
| [#4](https://github.com/software-mansion/legion_web/pull/4) | tom-ehh | 2026-08-03 | 332.8h | dimamik | dimamik | copilot-pull-request-reviewer[bot] | squash | Add better mounting |
| [#2](https://github.com/software-mansion/legion_web/pull/2) | tom-ehh | 2026-07-03 | 0.3h | tom-ehh (self) | dimamik | copilot-pull-request-reviewer[bot] | squash | Update readme and LICENSE attribution |

#### live-debugger

- Last merged PR (any author): `2026-11-10T09:51:33Z` · last non-staff, non-self-merged PR: `2026-11-10` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **9**; strict outside PRs in the top 15: **9/15**; their median open→merge: **124.1h**
- Open issues: **16** (GFI **0** / help wanted **0**) · open PRs: **0** · unclaimed small-diff candidates: **3**
- Review bots seen: copilot-pull-request-reviewer[bot] · merge methods: `{'squash': 9}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#1014](https://github.com/software-mansion/live-debugger/pull/1014) | RaphaelFakhri | 2026-11-10 | 161.2h | srzeszut | srzeszut | — | squash | Fix: reject non-integer execution time filter values |
| [#1012](https://github.com/software-mansion/live-debugger/pull/1012) | RaphaelFakhri | 2026-10-26 | 124.1h | hhubert6 | hhubert6 | copilot-pull-request-reviewer[bot] | squash | Fix: keep list and tuple element order in assigns |
| [#1007](https://github.com/software-mansion/live-debugger/pull/1007) | itamm15 | 2026-09-10 | 223.2h | srzeszut | srzeszut | — | squash | chore(refactor): delete `unused require Logger` warnings |
| [#1005](https://github.com/software-mansion/live-debugger/pull/1005) | Sullyvahnn-v2 | 2026-08-18 | 24.6h | p-malecki | p-malecki | — | squash | Docs: add privacy policy link to the footer |
| [#1001](https://github.com/software-mansion/live-debugger/pull/1001) | Sullyvahnn-v2 | 2026-07-17 | 3.5h | p-malecki | p-malecki | — | squash | Docs: fix navbar position |
| [#997](https://github.com/software-mansion/live-debugger/pull/997) | chgeuer | 2026-07-07 | 22.2h | kraleppa | kraleppa | copilot-pull-request-reviewer[bot] | squash | Fix recurring DETS "not properly closed" log from settings s |
| [#988](https://github.com/software-mansion/live-debugger/pull/988) | dl-alexandre | 2026-05-27 | 414.7h | GuzekAlan | GuzekAlan | copilot-pull-request-reviewer[bot] | squash | Fix MapSet assign summary updates |
| [#924](https://github.com/software-mansion/live-debugger/pull/924) | elepedus | 2026-02-23 | 275.9h | kraleppa | kraleppa | — | squash | Support Unix socket IP in endpoint configuration |
| [#929](https://github.com/software-mansion/live-debugger/pull/929) | bkilshaw | 2026-02-23 | 85.8h | kraleppa | kraleppa | — | squash | Use handle_continue to continue init instead of sending a me |

#### scarb

- Last merged PR (any author): `2026-11-18T12:50:34Z` · last non-staff, non-self-merged PR: `2026-11-10` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **11**; strict outside PRs in the top 15: **4/15**; their median open→merge: **386.9h**
- Open issues: **137** (GFI **5** / help wanted **9**) · open PRs: **2** · unclaimed small-diff candidates: **68**
- Review bots seen: none · merge methods: `{'squash': 11}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#3309](https://github.com/software-mansion/scarb/pull/3309) | RaphaelFakhri | 2026-11-10 | 123.7h | Arcticae | Arcticae, hakiers | — | squash | Keep external links in scarb doc output |
| [#3256](https://github.com/software-mansion/scarb/pull/3256) | maciektr | 2026-10-08 | 679.2h | hakiers | Arcticae, hakiers, wawel37 | — | squash | Save less caches in CI, to stay below 10gb limit |
| [#3211](https://github.com/software-mansion/scarb/pull/3211) | SashaMIT | 2026-09-01 | 650.1h | maciektr | Arcticae, maciektr | — | squash | ci: bind workflow inputs via env before shell |
| [#3239](https://github.com/software-mansion/scarb/pull/3239) | maciektr | 2026-08-27 | 27.5h | maciektr (self) | hakiers | — | squash | Only compress built test artifacts via nextest |
| [#3242](https://github.com/software-mansion/scarb/pull/3242) | maciektr | 2026-08-26 | 9.9h | maciektr (self) | hakiers | — | squash | Tune rust-cache on test run job |
| [#3240](https://github.com/software-mansion/scarb/pull/3240) | maciektr | 2026-08-26 | 8.9h | maciektr (self) | hakiers | — | squash | Bump nextest, partition by flat list of tests not binaries c |
| [#3238](https://github.com/software-mansion/scarb/pull/3238) | maciektr | 2026-08-26 | 7.7h | maciektr (self) | hakiers | — | squash | Add sccache step to ci |
| [#3243](https://github.com/software-mansion/scarb/pull/3243) | maciektr | 2026-08-26 | 3.8h | maciektr (self) | hakiers | — | squash | Use sccache for build-test step |
| [#3244](https://github.com/software-mansion/scarb/pull/3244) | maciektr | 2026-08-26 | 3.5h | maciektr (self) | hakiers | — | squash | Compile all test targets into a single binary |
| [#3226](https://github.com/software-mansion/scarb/pull/3226) | Sullyvahnn-v2 | 2026-08-20 | 72.7h | maciektr | maciektr | — | squash | feat: add privacy policy link to footer |
| [#3225](https://github.com/software-mansion/scarb/pull/3225) | maciektr | 2026-08-17 | 1.7h | maciektr (self) | hakiers | — | squash | Drop external echo server dependency |

#### cairo-lint

- Last merged PR (any author): `2026-11-09T14:28:36Z` · last non-staff, non-self-merged PR: `None` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **7**; strict outside PRs in the top 15: **0/15**; their median open→merge: **Noneh**
- Open issues: **32** (GFI **2** / help wanted **0**) · open PRs: **9** · unclaimed small-diff candidates: **22**
- Review bots seen: none · merge methods: `{'squash': 7}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#550](https://github.com/software-mansion/cairo-lint/pull/550) | maciektr | 2026-07-09 | 1.5h | maciektr (self) | Arcticae | — | squash | Fix tests after Cairo bump |
| [#549](https://github.com/software-mansion/cairo-lint/pull/549) | maciektr | 2026-07-09 | 2.7h | maciektr (self) | Arcticae, wawel37 | — | squash | Bump Cairo |
| [#531](https://github.com/software-mansion/cairo-lint/pull/531) | maciektr | 2026-04-23 | 0.1h | maciektr (self) | piotmag769 | — | squash | Fix lints after rust update |
| [#501](https://github.com/software-mansion/cairo-lint/pull/501) | maciektr | 2026-01-08 | 0.5h | maciektr (self) | wawel37 | — | squash | Fix build after Cairo update |
| [#478](https://github.com/software-mansion/cairo-lint/pull/478) | maciektr | 2025-11-24 | 0.1h | maciektr (self) | wawel37 | — | squash | Bump Cairo |
| [#469](https://github.com/software-mansion/cairo-lint/pull/469) | Draggu | 2025-11-13 | 1.6h | Draggu (self) | Arcticae | — | squash | Bump Cairo |
| [#455](https://github.com/software-mansion/cairo-lint/pull/455) | Draggu | 2025-10-23 | 0.0h | Draggu (self) | piotmag769 | — | squash | Bump cairo to `2.13.0` |

#### cairols

- Last merged PR (any author): `2026-11-17T11:15:47Z` · last non-staff, non-self-merged PR: `2026-11-13` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **6**; strict outside PRs in the top 15: **3/15**; their median open→merge: **1337.3h**
- Open issues: **113** (GFI **0** / help wanted **5**) · open PRs: **2** · unclaimed small-diff candidates: **51**
- Review bots seen: none · merge methods: `{'squash': 6}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#1331](https://github.com/software-mansion/cairols/pull/1331) | maciektr | 2026-11-13 | 3749.9h | hakiers | Arcticae, wawel37 | — | squash | Emit more specific popup for metadata fail with cairo versio |
| [#1392](https://github.com/software-mansion/cairols/pull/1392) | zakazaka95 | 2026-10-27 | 1337.3h | piotmag769 | Arcticae, piotmag769 | — | squash | Fix semantic highlighting for locals shadowing crate names |
| [#1425](https://github.com/software-mansion/cairols/pull/1425) | ddoktorski | 2026-10-20 | 7.7h | Arcticae | Arcticae, hakiers | — | squash | Add more repositories to notify script |
| [#1364](https://github.com/software-mansion/cairols/pull/1364) | maciektr | 2026-07-09 | 7.4h | maciektr (self) | Arcticae, wawel37 | — | squash | Bump Cairo |
| [#1317](https://github.com/software-mansion/cairols/pull/1317) | maciektr | 2026-06-02 | 90.1h | maciektr (self) | piotmag769, wawel37 | — | squash | Bump Cairo |
| [#1315](https://github.com/software-mansion/cairols/pull/1315) | maciektr | 2026-06-01 | 141.6h | maciektr (self) | Arcticae, piotmag769 | — | squash | Fix macro expansion code action |

#### cairo-profiler

- Last merged PR (any author): `2026-11-12T15:34:01Z` · last non-staff, non-self-merged PR: `2026-09-07` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **16**; strict outside PRs in the top 15: **2/15**; their median open→merge: **64.5h**
- Open issues: **22** (GFI **0** / help wanted **0**) · open PRs: **0** · unclaimed small-diff candidates: **9**
- Review bots seen: none · merge methods: `{'squash': 15}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#268](https://github.com/software-mansion/cairo-profiler/pull/268) | zakazaka95 | 2026-09-07 | 128.8h | piotmag769 | piotmag769 | — | squash | docs: add Starkup installation instructions |
| [#257](https://github.com/software-mansion/cairo-profiler/pull/257) | maciektr | 2026-06-17 | 198.0h | maciektr (self) | Arcticae, piotmag769 | — | squash | Test against latest scarb nightly |
| [#256](https://github.com/software-mansion/cairo-profiler/pull/256) | maciektr | 2026-06-08 | 0.2h | maciektr (self) | — | — | squash | Activate scheduled tests workflow |
| [#254](https://github.com/software-mansion/cairo-profiler/pull/254) | maciektr | 2026-06-08 | 153.7h | maciektr (self) | piotmag769 | — | squash | Run profiler tests on schedule against latest deps |
| [#252](https://github.com/software-mansion/cairo-profiler/pull/252) | maciektr | 2026-05-29 | 3.5h | maciektr (self) | piotmag769 | — | squash | Fix lints after rust upgrade |
| [#208](https://github.com/software-mansion/cairo-profiler/pull/208) | ksew1 | 2025-08-07 | 0.2h | THenry14 | THenry14 | — | squash | Fix clippy warnings |
| [#194](https://github.com/software-mansion/cairo-profiler/pull/194) | ksew1 | 2025-07-30 | 0.1h | ksew1 (self) | THenry14 | — | squash | Fix `RE_MONOMORPHIZATION` regex |
| [#191](https://github.com/software-mansion/cairo-profiler/pull/191) | ksew1 | 2025-07-16 | 0.7h | ksew1 (self) | THenry14 | — | squash | Release 0.10.0 |
| [#190](https://github.com/software-mansion/cairo-profiler/pull/190) | ksew1 | 2025-07-15 | 1.3h | ksew1 (self) | THenry14 | — | squash | Standardize printing |
| [#189](https://github.com/software-mansion/cairo-profiler/pull/189) | ksew1 | 2025-07-15 | 1.3h | ksew1 (self) | THenry14 | — | squash | Add tests for syscalls with missing execution info |
| [#188](https://github.com/software-mansion/cairo-profiler/pull/188) | ksew1 | 2025-07-15 | 1.1h | ksew1 (self) | THenry14 | — | squash | Migrate tests to foundry 0.46.0 and scarb 2.11.4 |
| [#186](https://github.com/software-mansion/cairo-profiler/pull/186) | ksew1 | 2025-07-10 | 30.6h | ksew1 (self) | THenry14, piotmag769 | — | squash | Account for syscalls in nodes without CairoExecutionInfo |
| [#185](https://github.com/software-mansion/cairo-profiler/pull/185) | ksew1 | 2025-07-10 | 30.4h | ksew1 (self) | THenry14, piotmag769 | — | squash | Migrate to cairo annotations 0.4.0 |
| [#178](https://github.com/software-mansion/cairo-profiler/pull/178) | ksew1 | 2025-06-18 | 66.1h | ksew1 (self) | piotmag769 | — | squash | Display address and selector as hex |
| [#177](https://github.com/software-mansion/cairo-profiler/pull/177) | ksew1 | 2025-06-18 | 65.0h | ksew1 (self) | piotmag769 | — | squash | Bump deps including cairo |

#### cairo-debugger

- Last merged PR (any author): `2026-11-12T16:17:24Z` · last non-staff, non-self-merged PR: `2026-02-12` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **21**; strict outside PRs in the top 15: **3/15**; their median open→merge: **131.1h**
- Open issues: **23** (GFI **0** / help wanted **0**) · open PRs: **2** · unclaimed small-diff candidates: **9**
- Review bots seen: none · merge methods: `{'squash': 15}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#78](https://github.com/software-mansion/cairo-debugger/pull/78) | ksew1 | 2026-02-12 | 0.8h | ksew1 (self) | piotmag769 | — | squash | Add support for `StepOut` |
| [#76](https://github.com/software-mansion/cairo-debugger/pull/76) | ksew1 | 2026-02-12 | 90.8h | ksew1 (self) | piotmag769 | — | squash | Add support for `Next` and `StepIn` |
| [#75](https://github.com/software-mansion/cairo-debugger/pull/75) | ksew1 | 2026-02-12 | 91.8h | ksew1 (self) | piotmag769 | — | squash | StackTrace requests support for inlined functions |
| [#74](https://github.com/software-mansion/cairo-debugger/pull/74) | ksew1 | 2026-02-12 | 91.6h | ksew1 (self) | piotmag769 | — | squash | Remove nesting in `build_stack_frame` |
| [#73](https://github.com/software-mansion/cairo-debugger/pull/73) | ksew1 | 2026-02-12 | 91.4h | piotmag769 | piotmag769 | — | squash | Build frames lazily |
| [#57](https://github.com/software-mansion/cairo-debugger/pull/57) | ksew1 | 2026-01-20 | 31.0h | ksew1 (self) | piotmag769 | — | squash | StackTrace requests support for non-inlined functions |
| [#51](https://github.com/software-mansion/cairo-debugger/pull/51) | ddoktorski | 2026-01-07 | 353.8h | ddoktorski (self) | piotmag769 | — | squash | Return function name in `StackTrace` response |
| [#49](https://github.com/software-mansion/cairo-debugger/pull/49) | ddoktorski | 2025-12-23 | 131.1h | piotmag769 | piotmag769 | — | squash | Verify breakpoints before setting |
| [#48](https://github.com/software-mansion/cairo-debugger/pull/48) | ddoktorski | 2025-12-23 | 171.6h | piotmag769 | piotmag769 | — | squash | Add basic breakpoints support |
| [#47](https://github.com/software-mansion/cairo-debugger/pull/47) | ddoktorski | 2025-12-22 | 147.4h | ddoktorski (self) | piotmag769 | — | squash | Pause execution on exact location |
| [#44](https://github.com/software-mansion/cairo-debugger/pull/44) | ddoktorski | 2025-12-17 | 44.2h | ddoktorski (self) | piotmag769 | — | squash | Send correct file in mocked `StackTrace` response |
| [#39](https://github.com/software-mansion/cairo-debugger/pull/39) | ddoktorski | 2025-12-08 | 88.6h | ddoktorski (self) | piotmag769 | — | squash | Separate request handling and client communication |
| [#38](https://github.com/software-mansion/cairo-debugger/pull/38) | ddoktorski | 2025-12-05 | 17.6h | ddoktorski (self) | piotmag769 | — | squash | Add debugger state |
| [#32](https://github.com/software-mansion/cairo-debugger/pull/32) | ddoktorski | 2025-12-05 | 168.9h | ddoktorski (self) | piotmag769 | — | squash | Support pause and continue requests |
| [#31](https://github.com/software-mansion/cairo-debugger/pull/31) | ddoktorski | 2025-12-05 | 168.4h | ddoktorski (self) | piotmag769 | — | squash | Integrate debugger with VM |

#### pathfinder

- Last merged PR (any author): `2026-11-12T23:27:01Z` · last non-staff, non-self-merged PR: `2026-09-09` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **76**; strict outside PRs in the top 15: **1/15**; their median open→merge: **177.7h**
- Open issues: **23** (GFI **0** / help wanted **0**) · open PRs: **0** · unclaimed small-diff candidates: **9**
- Review bots seen: none · merge methods: `{'squash': 7, 'rebase/fast-forward': 8}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#3612](https://github.com/software-mansion/pathfinder/pull/3612) | ddoktorski | 2026-10-23 | 1.3h | ddoktorski (self) | franciszekjob | — | squash | chore: fmt rust code for updated nightly |
| [#3609](https://github.com/software-mansion/pathfinder/pull/3609) | ddoktorski | 2026-10-23 | 22.5h | ddoktorski (self) | franciszekjob, integraledelebesgue | — | squash | doc: fix outdated and incorrect documentation |
| [#3600](https://github.com/software-mansion/pathfinder/pull/3600) | ddoktorski | 2026-10-20 | 169.4h | ddoktorski (self) | franciszekjob, integraledelebesgue | — | squash | chore(deps): set up dependabot |
| [#3605](https://github.com/software-mansion/pathfinder/pull/3605) | ddoktorski | 2026-10-19 | 2.1h | ddoktorski (self) | integraledelebesgue | — | squash | chore(deps): bump libp2p to 0.57 |
| [#3599](https://github.com/software-mansion/pathfinder/pull/3599) | ddoktorski | 2026-10-13 | 21.7h | ddoktorski (self) | integraledelebesgue | — | squash | chore(deps): fix npm dependabot alerts |
| [#3598](https://github.com/software-mansion/pathfinder/pull/3598) | ddoktorski | 2026-10-13 | 19.9h | ddoktorski (self) | integraledelebesgue | — | squash | chore(deps): fix rust dependabot alerts |
| [#3581](https://github.com/software-mansion/pathfinder/pull/3581) | ddoktorski | 2026-09-28 | 70.1h | ddoktorski (self) | franciszekjob, wawel37 | — | squash | chore(deps): update blockifier to `0.20.0-rc.1` |
| [#3551](https://github.com/software-mansion/pathfinder/pull/3551) | CHr15F0x | 2026-09-11 | 20.0h | CHr15F0x (self) | zvolin | — | rebase/fast-forward | test(rpc): add examples for preconfimred data related querie |
| [#3550](https://github.com/software-mansion/pathfinder/pull/3550) | CHr15F0x | 2026-09-09 | 1.2h | CHr15F0x (self) | zvolin | — | rebase/fast-forward | doc(metrics): add gateway_requests_in_flight |
| [#3549](https://github.com/software-mansion/pathfinder/pull/3549) | zakazaka95 | 2026-09-09 | 177.7h | CHr15F0x | CHr15F0x | — | rebase/fast-forward | fix(gateway): track cancelled requests |
| [#3548](https://github.com/software-mansion/pathfinder/pull/3548) | CHr15F0x | 2026-09-01 | 0.4h | CHr15F0x (self) | zvolin | — | rebase/fast-forward | chore: bump version to 0.24.0 |
| [#3547](https://github.com/software-mansion/pathfinder/pull/3547) | CHr15F0x | 2026-09-01 | 0.4h | CHr15F0x (self) | sistemd | — | rebase/fast-forward | feat: update blockifier and starknet_api |
| [#3546](https://github.com/software-mansion/pathfinder/pull/3546) | CHr15F0x | 2026-08-31 | 3.6h | CHr15F0x (self) | sistemd | — | rebase/fast-forward | feat: drop block_number from class related queries |
| [#3544](https://github.com/software-mansion/pathfinder/pull/3544) | CHr15F0x | 2026-08-31 | 148.5h | CHr15F0x (self) | sistemd | — | rebase/fast-forward | fix(rpc): slow gateway blocks DB pool on cold preconfirmed c |
| [#3542](https://github.com/software-mansion/pathfinder/pull/3542) | CHr15F0x | 2026-08-19 | 22.5h | CHr15F0x (self) | sistemd | — | rebase/fast-forward | refactor(rpc): error gracefully if pending data invariant no |

#### smelter

- Last merged PR (any author): `2026-11-17T13:03:29Z` · last non-staff, non-self-merged PR: `2026-11-09` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **2**; strict outside PRs in the top 15: **2/15**; their median open→merge: **334.8h**
- Open issues: **30** (GFI **0** / help wanted **0**) · open PRs: **16** · unclaimed small-diff candidates: **7**
- Review bots seen: none · merge methods: `{'squash': 2}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#2298](https://github.com/software-mansion/smelter/pull/2298) | michael-dm | 2026-11-09 | 431.5h | jerzywilczek | jerzywilczek | — | squash | [gpu-video] VideoToolbox: wrap IOSurfaces instead of using a |
| [#2320](https://github.com/software-mansion/smelter/pull/2320) | michael-dm | 2026-11-09 | 238.0h | wkozyra95 | wkozyra95 | — | squash | Encode Vulkan H264 synchronously |

#### starknet.py

- Last merged PR (any author): `2026-11-16T22:27:02Z` · last non-staff, non-self-merged PR: `2026-09-25` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **2**; strict outside PRs in the top 15: **1/15**; their median open→merge: **22.5h**
- Open issues: **16** (GFI **2** / help wanted **0**) · open PRs: **0** · unclaimed small-diff candidates: **12**
- Review bots seen: none · merge methods: `{'squash': 2}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#1725](https://github.com/software-mansion/starknet.py/pull/1725) | Sullyvahnn-v2 | 2026-09-25 | 22.5h | franciszekjob | franciszekjob, p-malecki | — | squash | Privacy policy footer |
| [#860](https://github.com/software-mansion/starknet.py/pull/860) | drknzz | 2023-03-16 | 20.5h | drknzz (self) | cptartur, war-in | — | squash | Fix tests |

#### starknet.swift

- Last merged PR (any author): `2026-11-16T22:27:31Z` · last non-staff, non-self-merged PR: `2025-09-26` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **9**; strict outside PRs in the top 15: **7/15**; their median open→merge: **62.8h**
- Open issues: **17** (GFI **2** / help wanted **0**) · open PRs: **0** · unclaimed small-diff candidates: **9**
- Review bots seen: none · merge methods: `{'squash': 9}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#257](https://github.com/software-mansion/starknet.swift/pull/257) | dioKaratzas | 2025-09-26 | 62.8h | franciszekjob | franciszekjob | — | squash | feat: add dynamic linking option to fix SwiftUI preview issu |
| [#241](https://github.com/software-mansion/starknet.swift/pull/241) | dioKaratzas | 2025-07-27 | 61.7h | franciszekjob | franciszekjob | — | squash | Update dependencies for Swift 6.2 compatibility |
| [#234](https://github.com/software-mansion/starknet.swift/pull/234) | dioKaratzas | 2025-06-11 | 19.3h | franciszekjob | franciszekjob | — | squash | Add init method to StarknetResourceBoundsMapping |
| [#157](https://github.com/software-mansion/starknet.swift/pull/157) | dmcrodrigues | 2024-02-28 | 164.4h | DelevoXDG | DelevoXDG, mluisbrown | — | squash | Change signing methods which are no longer async |
| [#119](https://github.com/software-mansion/starknet.swift/pull/119) | GoodDaisy | 2023-11-14 | 83.6h | DelevoXDG | DelevoXDG | — | squash | Fix typo |
| [#82](https://github.com/software-mansion/starknet.swift/pull/82) | dioKaratzas | 2023-07-18 | 263.6h | bartekryba | bartekryba | — | squash | [ADD] Support for cairo1 account calldata |
| [#84](https://github.com/software-mansion/starknet.swift/pull/84) | dioKaratzas | 2023-07-18 | 24.2h | bartekryba | bartekryba | — | squash | [ADD]  Implement starknet_estimateMessageFee method |
| [#78](https://github.com/software-mansion/starknet.swift/pull/78) | bartekryba | 2023-07-05 | 456.2h | bartekryba (self) | THenry14 | — | squash | Added `simulateTransaction` endpoint to the rpc provider |
| [#76](https://github.com/software-mansion/starknet.swift/pull/76) | bartekryba | 2023-05-26 | 23.0h | bartekryba (self) | THenry14 | — | squash | Added optional nonce parameter to execute method |

#### starknet-jvm

- Last merged PR (any author): `2026-11-16T15:15:15Z` · last non-staff, non-self-merged PR: `2026-11-12` · merged PRs in the 100-closed sample: (see count below)
- Community-classified PRs in sample: **14**; strict outside PRs in the top 15: **4/15**; their median open→merge: **144.2h**
- Open issues: **17** (GFI **0** / help wanted **0**) · open PRs: **2** · unclaimed small-diff candidates: **9**
- Review bots seen: none · merge methods: `{'squash': 14}`

| PR | Author | Merged (UTC) | Open→merge | Merger | Human approvals | Bots | Method | Title |
|---|---|---|---|---|---|---|---|---|
| [#645](https://github.com/software-mansion/starknet-jvm/pull/645) | RaphaelFakhri | 2026-11-12 | 174.1h | franciszekjob | franciszekjob | — | squash | Fix `estimateTip` capping tips at `Int.MAX_VALUE` |
| [#610](https://github.com/software-mansion/starknet-jvm/pull/610) | ksew1 | 2025-12-09 | 0.1h | ksew1 (self) | MKowalski8, cptartur | — | squash | Bump version to `0.17.0` |
| [#609](https://github.com/software-mansion/starknet-jvm/pull/609) | ksew1 | 2025-12-09 | 21.7h | ksew1 (self) | cptartur, franciszekjob | — | squash | Remove command workaround with sncast |
| [#608](https://github.com/software-mansion/starknet-jvm/pull/608) | ksew1 | 2025-12-09 | 22.9h | ksew1 (self) | cptartur, franciszekjob | — | squash | Support RPC 0.10.0 |
| [#607](https://github.com/software-mansion/starknet-jvm/pull/607) | ksew1 | 2025-12-09 | 22.0h | ksew1 (self) | cptartur, franciszekjob | — | squash | Allow using devnet from path |
| [#552](https://github.com/software-mansion/starknet-jvm/pull/552) | MEJIOMAH17 | 2025-04-16 | 114.3h | franciszekjob | franciszekjob | — | squash | ExecuteFromOutsideV2 |
| [#195](https://github.com/software-mansion/starknet-jvm/pull/195) | Solpatium | 2022-11-28 | 92.1h | Solpatium (self) | THenry14, cptartur | — | squash | Feat/address checksum |
| [#163](https://github.com/software-mansion/starknet-jvm/pull/163) | bartekryba | 2022-11-22 | 1004.1h | Solpatium | Solpatium, THenry14, cptartur | — | squash | Typed Data |
| [#176](https://github.com/software-mansion/starknet-jvm/pull/176) | Solpatium | 2022-11-09 | 142.2h | Solpatium (self) | cptartur | — | squash | Support deploy account tx |
| [#173](https://github.com/software-mansion/starknet-jvm/pull/173) | Solpatium | 2022-11-04 | 72.6h | Solpatium (self) | cptartur | — | squash | Fix GatewayProvider.getStorageAt |
| [#161](https://github.com/software-mansion/starknet-jvm/pull/161) | Solpatium | 2022-10-11 | 5.0h | Solpatium (self) | bartekryba | — | squash | Add missing type to estimate fee |
| [#157](https://github.com/software-mansion/starknet-jvm/pull/157) | Solpatium | 2022-10-11 | 23.4h | Solpatium (self) | cptartur | — | squash | Fix/get nonce block |
| [#142](https://github.com/software-mansion/starknet-jvm/pull/142) | bartekryba | 2022-09-27 | 0.9h | bartekryba (self) | Solpatium, cptartur | — | squash | Made sign method public |
| [#88](https://github.com/software-mansion/starknet-jvm/pull/88) | bartekryba | 2022-08-29 | 99.1h | Solpatium | cptartur | — | squash | Add account tests |

## Contribution gates by repo (verbatim-file evidence)

- **voyager** — AGENTS.md + CLAUDE.md + `.github/workflows/claude-review.yml` (trigger restricted to OWNER/MEMBER/COLLABORATOR). No CONTRIBUTING.md, no PR template. Starter labels: GFI+HW. No CLA file.
- **popcorn** — No CONTRIBUTING.md, no PR template, no CLA, no starter labels. Example AGENTS.md files only under `examples/`.
- **legion** — No CONTRIBUTING.md, no PR template, no CLA. Starter labels: GFI+HW (present but unused: 0 open issues).
- **legion_web** — No CONTRIBUTING.md, no PR template, no CLA. Starter labels: GFI+HW (unused: 0 open issues).
- **live-debugger** — CONTRIBUTING.md (`https://github.com/software-mansion/live-debugger/blob/main/CONTRIBUTING.md`) — explicit welcome, issue-first for features, regression test required, no AI rule, no CLA. Starter labels: GFI+HW (both unused). No PR template.
- **scarb** — CONTRIBUTING.md — 'Scarb is actively developed and open for contributions! Grab any unassigned issue labeled help wanted / good first issue'; small PRs, tests, `cargo test`. AGENTS.md is agent-local (stacked PRs, targeted tests), not a contributor ban. CODEOWNERS. No CLA, no AI-contribution rule, no PR template.
- **cairo-lint** — CONTRIBUTING.md — doc each lint, insta snapshot tests, `cargo test`; no CLA/AI rule. CODEOWNERS. Starter label GFI (2 open). No PR template.
- **cairols** — CONTRIBUTING.md — 'actively developed and open for contributions; grab unassigned help wanted / good first issue', discuss first, e2e tests required. CODEOWNERS. No CLA/AI rule. Starter labels GFI+HW (HW 5 open).
- **cairo-profiler** — PR template (`.github/pull_request_template.md`), no CONTRIBUTING.md, no CODEOWNERS, no CLA, no starter labels.
- **cairo-debugger** — No CONTRIBUTING.md, no PR template, no CODEOWNERS, no CLA. Starter labels GFI+HW (unused).
- **pathfinder** — `contributing.md` — 'comment on the issue or open a PR', fmt/test, conventional commits, no extra merge commits. PR template + CODEOWNERS. No CLA/AI rule. No starter labels.
- **smelter** — CODEOWNERS + per-area CLAUDE.md, no CONTRIBUTING.md, no PR template, no CLA. No starter labels.
- **starknet.py** — CONTRIBUTING.md — welcome contributions, check issues/PRs first, test thoroughly, fork workflow. PR template + CODEOWNERS. No CLA/AI rule. Starter label GFI (2 open).
- **starknet.swift** — PR template + CODEOWNERS, no CONTRIBUTING.md, no CLA. Starter label GFI (2 open).
- **starknet-jvm** — PR template + CODEOWNERS, no CONTRIBUTING.md, no CLA. No starter labels.

## The 5 best concrete candidate issues

All five: open, unassigned, zero comments from claimants, no PR in **any** state
referencing the number (checked with `gh search prs --repo <repo> <n> --state all`),
and small-diff by body inspection. Ages as of 2026-11-18.

1. **software-mansion/scarb#1041** — "Generate all possible fields for
   `experimental-features` in manifest documentation" — 1044d old, 0 comments.
   Docs-only: populate `website/docs/reference/manifest.md#experimental_features`
   from the `ExperimentalFeaturesConfig` struct. Fits the repo with the largest
   starter-issue supply and an explicit open-for-contributions CONTRIBUTING.md.
   https://github.com/software-mansion/scarb/issues/1041
2. **software-mansion/pathfinder#3615** — "Improve snapshot docs" — 8d old, 0
   comments. Body names two concrete doc edits (table of snapshots inline, move
   "How Snapshots Are Made" to the bottom). Repo has 0 open PRs and a contributing
   file that says comment-on-issue **or** open a PR.
   https://github.com/software-mansion/pathfinder/issues/3615
3. **software-mansion/starknet-jvm#652** — "Centralize shared JVM and Android
   dependency versions" — 5d old, 0 comments, body gives the mechanism
   (`gradle/libs.versions.toml`) and two Gradle doc links. Mechanical, testable by
   build. Repo's most recent outside PR merged 6 days ago.
   https://github.com/software-mansion/starknet-jvm/issues/652
4. **software-mansion/pathfinder#3622** — "Performance tuning docs guide" — 6d
   old, 1 comment from a maintainer giving scoping advice (separate sections per
   knob, separate workloads). Docs-only, 0 open PRs, fresh.
   https://github.com/software-mansion/pathfinder/issues/3622
5. **software-mansion/cairo-profiler#79** — "Update `README.md`" — 897d old,
   1 comment ("+ maintaining.md with info about releases and stuff"). Docs-only,
   0 open PRs. Weaker than 1–4 on freshness; included because the repo merged a
   docs PR from an outsider in 129h (`#268`) and has no PR backlog.
   https://github.com/software-mansion/cairo-profiler/issues/79

Runners-up worth a second look: `starknet-jvm#648` / `starknet.py#1738` /
`starknet.swift#276` ("Setup typo checks in CI", all 8d old, all empty bodies —
the spec is undefined, so scope is a guess); `scarb#1441` (GFI+HW, 0 comments, but
a config-deserialization feature, not a tiny diff); `cairo-lint#115` (`ok_expect`
lint, 0 comments — medium diff, and this repo has 9 open PRs).

Explicitly **avoid** the superficially attractive `scarb#623` and `scarb#1152`:
both carry "I'd like to take this issue" comments (knownothing10, Supa-mega,
Nityam573). `cairo-lint#82` has two OnlyDust applications. They are claimed in
practice despite empty assignee fields.

## Rejection / dormancy signals

- **voyager** — 0 community-classified PRs in 100 closed, 0 open issues, 14 open
  PRs, and an AI-review workflow whose trigger is restricted to
  `OWNER/MEMBER/COLLABORATOR` (`@claude review`). No explicit "no outside PRs"
  rule exists — inference only, but the evidence points one way.
- **legion / legion_web** — 100% of merges come from `tom-ehh`; 7/15 and 8/14 are
  self-merges, the rest approved solely by `dimamik` (SWM COLLABORATOR). Both
  carry GFI/HW labels with **zero** open issues. The labels are decorative.
- **cairo-lint** — 7/7 sample PRs self-merged, all "Bump Cairo" / "Fix tests after
  Cairo bump" internal maintenance; 9 open PRs; last non-self-merge 2025-11-13.
- **cairo-debugger** — last non-self-merged outside PR 2026-02-12 (9 months);
  12/15 sample self-merged.
- **starknet.swift** — last genuine outside merge 2025-09-26 (14 months), despite
  active maintainer merges through 2026-11-16. Two GFI issues opened 8d ago are
  the only recent onboarding signal.
- **smelter** — only 2 outside PRs in the sample, both from one author
  (`michael-dm`), median 335h; 16 open PRs is the largest backlog in the set.
- **scarb / cairo-profiler / cairols / pathfinder** — high apparent community
  volume is mostly write-access maintainers self-merging dependency bumps. The
  genuine outside lane exists but is thin; counts are in the summary table.
- **CLA** — no CLA file, bot, or CLA check run was found in any of the 15 trees
  (searched tree paths for `cla`, `clabot`; no `.github/cla*`). No repo's
  CONTRIBUTING.md states an AI/LLM contribution rule. Neutral on both gates.
