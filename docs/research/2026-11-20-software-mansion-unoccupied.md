# software-mansion: unoccupied fast-merge targets (2026-11-20)

Scope: read-only org sweep. Answers which actively maintained `software-mansion`
repos have open issues with no linked open PR, no maintainer ownership claim and
fast community merges, and are therefore good targets for small fast-merge fix
PRs. No clone, fork, push, PR, issue comment or upstream commit.

Excluded before screening: `TypeGPU` (owner veto), all cairo/protostar repos,
`starknet.py` + `starknet-jvm` (occupied by us), `argent` + `cairols` (we already
have merged PRs there).

Evidence tags: **[F]** fetched primary source or GitHub API; **[I]** inference
from the cited facts. Every [F] row carries the exact `gh api` command or URL.

Owner footprint: `gh api "search/issues?q=org:software-mansion+is:pr+author:stussysenik"`
— `starknet.py#1755`, `starknet-jvm#658`, `TypeGPU#3389` open; `argent#2001`,
`argent#2002` MERGED 2026-11-19; `cairols#1452` MERGED 2026-11-20;
`agentic-engineering#49` closed unmerged. [F]

## Verdict

PASS — three repos qualify as UNOCCUPIED: `react-native-gesture-handler`,
`react-native-audio-api`, `enriched-markdown`. Top recommendation:
`software-mansion/react-native-gesture-handler` — fastest community review
(11–20h to first insider review), 14 external merges by 13 distinct people in
30 days, only 1 of 11 open PRs linked to an issue, and CONTRIBUTING explicitly
welcomes PRs. [F][I]

## Classification table

`Ext merges / people` = external CONTRIBUTOR merges in the 30d to 2026-11-20 /
distinct external authors. `Linked` = open PRs linked to an open issue.

| Repo | Last merge | Open issues / PRs | Ext merges / people | Avg community merge | Linked | Occupied? | Evidence |
|---|---|---|---|---|---|---|---|
| react-native-gesture-handler | 2026-11-16 | 13 / 11 | 14 / 13 | 3.8d | 1 | UNOCCUPIED | `gh api "search/issues?q=repo:software-mansion/react-native-gesture-handler+is:pr+is:open+linked:issue"` returns 1; [F] below |
| react-native-audio-api | 2026-11-19 | 13 / 15 | 14 / 6 | 4.9d | 2 | UNOCCUPIED (caveat) | CONTRIBUTING grants issue fixes; #1433 planned by maintainer; [F] below |
| enriched-markdown | 2026-11-20 | 63 / 46 | 13 / 10 | 7d | 10 | UNOCCUPIED (caveat) | 10 of 46 PRs linked; API changes need prior issue; [F] below |
| react-native-executorch | 2026-11-20 | 34 / 5 | 8 / 5 | ~1d | 1 | OCCUPIED | 25/34 issues maintainer-authored, 15 assigned; CONTRIBUTING "Before writing any code reach out to us." [F] |
| react-native-enriched-html | 2026-11-20 | 35 / 32 | 14 / 6 | 20d | 14 | OCCUPIED | hejsztynx 6 + relextm19 4 of 14 merges; slow [F] |
| react-native-screens | 2026-11-20 | 212 / 214 | 42 / 9 | 9.2d | 81 | OCCUPIED | Loloekk 17 + kmichalikk 17 dominate [F] |
| argent | 2026-11-20 | 16 / 153 | 39 / 10 | 2.8d | n/a | OCCUPIED | patrickmichalik 25 of 39; our merged #2001/#2002 [F] |
| popcorn | 2026-11-20 | 28 / 7 | 20 / 2 | 4.3d | n/a | OCCUPIED | mat-hek 19 of 20 merges [F] |
| react-native-bottom-sheet | 2026-11-14 | 7 / 3 | 26 / 5 | 8.3d | n/a | OCCUPIED | Skalakid 20 of 26 merges [F] |
| smelter | 2026-11-20 | 30 / 18 | 2 / 1 | 13.9d | n/a | OCCUPIED | insider-dominated (wkozyra95); 2 external merges [F] |
| runntime | 2026-11-20 | 14 / 15 | 5 / 2 | 5.3d | n/a | OCCUPIED | chmjkb dominates; TypeGPU-adjacent [F] |
| voyager | 2026-11-20 | 0 / 14 | 0 | n/a | n/a | OCCUPIED | 38 merges, 0 external; 0 open issues [F] |
| radon-ide | 2026-10-23 | 131 / 7 | 0 | n/a | n/a | OCCUPIED | no external merge in 30d; last push ~1 month [F] |
| react-native-reanimated | 2026-11-20 | 178 / 220 | 5 | 39.2d | n/a | OCCUPIED | huge backlog, 39d community merge [F] |
| react-native-svg | 2026-11-18 | 168 / 109 | 11 | 10.2d | n/a | OCCUPIED | backlog, 10d community merge [F] |
| starknet.swift | 2026-11-16 | 17 / 0 | 0 | n/a | n/a | OCCUPIED | 0 external merges; 0 open issues [F] |
| pathfinder | 2026-11-12 | 23 / 0 | 3 (1 person) | n/a | n/a | OCCUPIED | 3 external merges by one person; 0 open issues [F] |
| maat | 2026-11-17 | 7 / 0 | 0 | n/a | n/a | OCCUPIED | 0 external merges; 0 open issues [F] |
| legion | 2026-11-17 | 0 / 2 | 1 | n/a | n/a | OCCUPIED | no open issues [F] |
| pulsar | 2026-11-16 | 1 / 4 | 2 | 4.5d | n/a | OCCUPIED | tiny 1-issue queue [F] |
| live-debugger | 2026-11-10 | 16 / 1 | 3 (2 people) | 7.4d | n/a | BORDERLINE | low volume; RaphaelFakhri + srzeszut; not a top pick [F] |
| kmp-maps | 2026-06-02 | 8 / 14 | 36 / 8 | 1.4d | n/a | OCCUPIED | fast but dormant ~5 months (last push 2026-06-02) [F] |

## UNOCCUPIED — ranked

1. **react-native-gesture-handler** (top pick) — only 1 of 11 open PRs is linked
   to an issue (`gh api "search/issues?q=repo:software-mansion/react-native-gesture-handler+is:pr+is:open+linked:issue"`);
   14 external merges by 13 different people in 30d, median-to-first-insider
   review 11–20h (#4692 created 11-12, first insider review 11-13 09:45),
   CONTRIBUTING: "All PRs are welcome, but talk to us before you start working
   on something big." Caveat: 3 issues assigned to insiders (#3344, #2622
   latekvo; #2616 j-piasecki) — pick an unassigned one. [F]

2. **react-native-audio-api** — CONTRIBUTING explicitly grants issue fixes:
   "To contribute by resolving already opened issues… we will review it as soon
   as possible" (`https://raw.githubusercontent.com/software-mansion/react-native-audio-api/main/CONTRIBUTING.md`);
   reviews 37min–2d (#1449 created 11-16 11:14, reviewed 11:51). Caveats:
   SomePersonFromMars 5 + abboskhon-dev 5 of 14 merges, 2 issues assigned
   (#1416, #1363 to maciejmakowski2003), and #1433 has maintainer intent
   "pull API is desired approach" — avoid those. [F]

3. **enriched-markdown** — 13 external merges by 10 people in 30d, reviews
   ~11–16h (#1138 created 11-06 21:01, reviewed 11-07 13:35); generous issue
   pool, though 10 of 46 open PRs are already linked. Caveats: CONTRIBUTING
   "For pull requests that change the API or implementation, discuss with
   maintainers first by opening an issue"; many of the 21 assigned issues go to
   insiders (eszlamczyk, maksg, hryhoriiK97) — pick unassigned and non-API. [F]

## OCCUPIED — reasons

- **Already contributed to by us**: `argent` (#2001/#2002 merged), `cairols`
  (#1452 merged), plus open PRs in `starknet.py#1755`, `starknet-jvm#658`,
  `TypeGPU#3389` — all excluded per the owner footprint above. [F]
- **Single-contributor dominance**: `react-native-screens` (Loloekk 17 +
  kmichalikk 17), `argent` (patrickmichalik 25/39), `popcorn` (mat-hek 19/20),
  `react-native-bottom-sheet` (Skalakid 20/26), `react-native-enriched-html`
  (hejsztynx 6 + relextm19 4/14), `runntime` (chmjkb), `smelter`
  (wkozyra95) — one or two people own the queue. [F]
- **Roadmap-owned / assigned**: `react-native-executorch` — 25 of 34 issues
   maintainer-authored, 15 assigned mostly to msluszniak/barhanc, CONTRIBUTING
   "Before writing any code reach out to us." [F]
- **Slow or backlogged**: `react-native-reanimated` (39.2d community merge,
   178 issues/220 PRs), `react-native-svg` (10.2d, 168/109),
   `react-native-enriched-html` (20d). [F]
- **Low throughput or dormant**: `kmp-maps` (last push 2026-06-02, ~5 months),
   `radon-ide` (2026-10-23), `voyager`/`starknet.swift`/`pathfinder`/`maat`/
   `legion` (0 open issues or 0 external merges), `pulsar` (1 issue),
   `live-debugger` (3 merges by 2 people, borderline only). [F]

## Sources

- Org repo inventory: `gh api "orgs/software-mansion/repos?per_page=100&type=public&sort=pushed&direction=desc"`
- Owner PR footprint: `gh api "search/issues?q=org:software-mansion+is:pr+author:stussysenik"`
- Issue/PR split: `gh api "search/issues?q=repo:<repo>+is:issue+is:open"` and `...is:pr+is:open`
- Linked open PRs: `gh api "search/issues?q=repo:<repo>+is:pr+is:open+linked:issue"`
- Community merges/authors: `gh api "repos/software-mansion/<repo>/pulls?state=closed&sort=updated"` filtered to `author_association=CONTRIBUTOR`
- Assignee scan: `gh api "repos/software-mansion/<repo>/issues?state=open"` filtered on `.assignees`
- Review latency: `gh api "repos/software-mansion/<repo>/pulls/<n>/reviews"` (top-level `.author_association`, not `.user.author_association`)
- Org page (counts cross-check): `https://github.com/orgs/software-mansion/repositories?type=all`
- gesture-handler CONTRIBUTING: `https://github.com/software-mansion/react-native-gesture-handler/blob/main/packages/docs-gesture-handler/versioned_docs/version-1.x/contributing.md`
- audio-api CONTRIBUTING: `https://raw.githubusercontent.com/software-mansion/react-native-audio-api/main/CONTRIBUTING.md`

## Consequence

Open a small, unassigned, non-API bug-fix PR in `react-native-gesture-handler`
first; run the upstream PR gate (mine recent merged community PRs, set the
`stussysenik` noreply identity, RED repro, strict checks, target's own PR
template) before any commit. `react-native-audio-api` and `enriched-markdown`
are the second and third choices with the caveats above. Do not start in any
OCCUPIED repo until its blocker clears. [I]

## Selected issue — 2026-11-20

**`react-native-gesture-handler#4703`** — docs-only change, 0 comments, 0
assignees, filed 11-19 by Elehiggle (merged contributor #4634). Change the
`useNativeGesture({})` call in the example at
`packages/docs-gesture-handler/docs/gestures/use-native-gesture.mdx:67` to
`useNativeGesture({ disallowInterruption: true })` and add one sentence on when
a wrapped scroll view with pressable rows needs it. The page already documents
`disallowInterruption` at line 110, so the edit follows existing guidance. No
native build or device needed; docs fixes merged same-day (#4695 on 11-16). [F][I]

Disqualified on collision check:
- `#4670` — JaydeepAgravat claimed it 11-06 with a fix plan; m-bert steered to
  Worklets bundle mode 11-10; reporter confirmed mostly fixed on 3.5.0. [F]
- `#4656` — aliassar asked to work on it 11-02; root cause filed upstream in
  callstack/react-native-testing-library#1957; adjacent #4694 already merged. [F]
- `#4690` — open docs PR on ScrollView, but different file and fixes #2624/#2616;
  no overlap with #4703's file. [F]
