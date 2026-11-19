# 2026-11-19 — Rust UI/frontend frameworks: outsider-merge target check

Read-only scan of the six named Rust UI/frontend frameworks. No repo was cloned,
forked, starred, commented on, or written to. All numbers come from `gh api` REST
calls on 2026-11-19, `gh` authenticated as `stussysenik`, listed verbatim in
[Sources](#sources) and reproducible from the raw windows in `/tmp/rustui/`.

Scope: `DioxusLabs/dioxus`, `leptos-rs/leptos`, `yewstack/yew`, `iced-rs/iced`,
`emilk/egui`, `sycamore-rs/sycamore`. No repo owned by a parallel agent
(oxcaml/deno/warp/ClickHouse, DataFusion/DuckDB/Polars/RisingWave/Arrow-rs/
Superset) was touched.

## Verdict — do not unseat langfuse

Keep the locked `langfuse/langfuse` focus. None of the six gives a better
verified outsider path than the 16.19 h / 56.88 % / n=109 langfuse baseline
(`DOCS.md`, owner baseline).

1. `iced-rs/iced` is the only credible fast-merge alternative: 6-month window
   14.54 h / 62.1 % <24h / n=29, 3-month 17.67 h / 55.6 % / n=18, and a real
   7 `good first issue` / 18 `help wanted` backlog. Price: a newcomer-hostile
   `CONTRIBUTING.md`, no community merge since 2026-10-16, and pure UI/systems
   work that grows no AI/ML skill. [F]
2. `DioxusLabs/dioxus` shows real recent outsider merges (6-month 19.77 h /
   51.9 % / n=27) and 8 GFI issues, but 66 % of its full-window merges are
   MEMBER (`gh: repos/DioxusLabs/dioxus/pulls`), the newest GFI issue is
   2026-03-15, and there is no `CONTRIBUTING.md`. [F]
3. `leptos-rs/leptos` has the clearest, most reasonable AI policy of the set
   and a very fresh last push (2026-11-17), but 69.21 h / 18.3 % full-window and
   66.18 h / 18.0 % 6-month make it slow, and it has 0 GFI / 0 HW. [F]
4. `emilk/egui` is the only one with real AI/ML adjacency (Rerun sponsorship,
   README lines 118, 372-374), but 6-month 504.36 h / 8.8 % is the slowest
   active lane here, and its LLM policy can close PRs as "LLM slop". [F]
5. `yewstack/yew` and `sycamore-rs/sycamore` are effectively closed to outsiders:
   sycamore's last community merge was 2025-12-02 with 80 % MEMBER merges and a
   solo maintainer; yew's full-window median is 1483.87 h with its last real
   commit 2026-08-26. [F]

**Picked lane:** stay on langfuse. Rust Frontend remains a secondary outsider
lane worth one bounded PR, not a replacement. If a second lane is opened, pick
iced for merge speed only — accept that it buys no AI/ML credit.

## Master table

`median h`, `%<24h`, `n` = substantive community merged PRs in the full 200-row
recent window. Community = `author_association` in `CONTRIBUTOR`, `NONE`,
`FIRST_TIME_CONTRIBUTOR`, `FIRST_TIMER`; bots and dependency/version-bump titles
removed; `merged_at` set. Merge latency is `merged_at − created_at`, measuring
**responsiveness, not review quality**.

| Repo | Stack | Stars | Last push | Median h | %<24h | n | Last community merge | GFI / HW | Flag |
|---|---|---:|---|---:|---:|---:|---|---|---|
| `iced-rs/iced` | Rust, wgpu/global UI | 32074 | 2026-11-16 | 54.45 | 42.5 | 73 | 2026-10-16 | 7 / 18 | best recent cut; newcomer-hostile doc |
| `DioxusLabs/dioxus` | Rust, React-like fullstack | 39844 | 2026-11-13 | 59.36 | 42.9 | 42 | 2026-11-11 | 8 / 2 | SKEW (66 % MEMBER) |
| `leptos-rs/leptos` | Rust, fine-grained reactive web | 21553 | 2026-11-17 | 69.21 | 18.3 | 104 | 2026-11-17 | 0 / 0 | clear AI policy |
| `emilk/egui` | Rust, immediate-mode GUI | 32374 | 2026-11-18 | 721.72 | 6.9 | 72 | 2026-11-11 | 4 / 11 | AI/ML adjacency; slowest active |
| `yewstack/yew` | Rust, React-like WASM | 32863 | 2026-10-30 | 1483.87 | 20.0 | 20 | 2026-08-24 | 0 / 0 | dormant for PRs |
| `sycamore-rs/sycamore` | Rust, fine-grained reactive | 3370 | 2026-11-19 | 17.08 | 52.9 | 34 | 2025-12-02 | 1 / 0 | SKEW (80 % MEMBER); stale |

`GFI / HW` = open **issues** carrying `good first issue` / `help wanted`
(`gh: search/issues?q=repo:<R>+is:issue+is:open+label:"good first issue"`).
Counts reconfirmed on 2026-11-19: dioxus 8/2, leptos 0/0, yew 0/0, iced 7/18,
egui 4/11, sycamore 1/0. A zero means no open issue carries the label.

## Recent-window cut — the numbers to plan against

The full window is distorted by years-old PRs in yew/egui/dioxus/sycamore. These
are the same community merges filtered by `created_at` cutoffs.

| Repo | Full: h / %<24h (n) | Created ≥ 2026-05-19 (6 mo) | Created ≥ 2026-08-19 (3 mo) |
|---|---:|---:|---:|
| `iced-rs/iced` | 54.45 / 42.5 % (73) | **14.54 / 62.1 % (29)** | **17.67 / 55.6 % (18)** |
| `DioxusLabs/dioxus` | 59.36 / 42.9 % (42) | 19.77 / 51.9 % (27) | 35.90 / 44.4 % (9) |
| `leptos-rs/leptos` | 69.21 / 18.3 % (104) | 66.18 / 18.0 % (100) | 46.03 / 25.0 % (36) |
| `emilk/egui` | 721.72 / 6.9 % (72) | 504.36 / 8.8 % (57) | 228.77 / 11.9 % (42) |
| `yewstack/yew` | 1483.87 / 20.0 % (20) | 28.70 / 50.0 % (2) | 10.83 / 100 % (1) |
| `sycamore-rs/sycamore` | 17.08 / 52.9 % (34) | no data (n=0) | no data (n=0) |

Read: iced and dioxus are genuinely fast for outsiders right now; sycamore's
attractive 17.08 h full-window median comes entirely from 2025-era merges and
has no recent support; yew's 2-PR and 1-PR recent cuts are too thin to trust.

Merged-association mix across each full window (`gh: repos/<R>/pulls`, `merged_at`
set): dioxus 86 MEMBER / 43 CONTRIBUTOR / 1 NONE; leptos 112 CONTRIBUTOR /
38 COLLABORATOR; yew 84 MEMBER / 43 CONTRIBUTOR; iced 57 MEMBER / 71 CONTRIBUTOR
/ 4 NONE; egui 58 OWNER / 17 COLLABORATOR / 70 CONTRIBUTOR / 3 NONE; sycamore
145 MEMBER / 35 CONTRIBUTOR / 2 NONE. High MEMBER/OWNER share means the literal
community number can hide staff review load — the SKEW flag.

## Per-repo notes

**`iced-rs/iced`** — Lane: a small widget fix or example in `widgets/` / `examples/`
with a test; MIT, 533 open issues. Gates: no CLA/DCO workflow, branch protection
returns 404 on default branch (`gh: repos/iced-rs/iced/branches/master/protection`);
`CONTRIBUTING.md:5` states the core team "does not have time to mentor nor babysit
new contributors" and a contribution "will be dismissed" if review costs more
than rewriting it; `:9` says a reply "maybe months!" can pass. GFI backlogs are
stale (mostly 2019-2021); unclaimed candidates #478, #286, #896. Check: open PRs
fetched (`gh: repos/iced-rs/iced/pulls?state=open`) and title/body grepped for the
issue numbers — no open PR references them. AI/ML skill growth: none; pure
renderer/widget systems. [F]

**`DioxusLabs/dioxus`** — Lane: a bounded component or hook fix; 920 open issues,
no `CONTRIBUTING.md` (only `AGENTS.md`). Gates: no CLA/DCO, branch protection 404
(`gh: repos/DioxusLabs/dioxus/branches/main/protection`). 8 GFI issues but newest
2026-03-15; #5408 claimed by comment (`BTF-Kabir-2020`, 2026-07-21) and #5500
claimed by PR #5612 — both avoid. 66 % MEMBER share in full window means the
42.9 % is partly staff-paced. [F]

**`leptos-rs/leptos`** — Lane: a small self-contained fix; the AI policy is the
most explicit and workable of the six. `AI_POLICY.md:15` "you are responsible for
the code"; `:16` do not copy-paste AI output to communicate; `:24` "if you think
you found a bug, open an issue first, not a PR"; `:25` "a good PR is small and
self-contained". 0 GFI / 0 HW — no labeled starter backlog. Full and recent cuts
both slow (69.21 h / 66.18 h). [F]

**`emilk/egui`** — Lane: a small GUI fix; 1177 open issues, 4 GFI / 11 HW.
AI/ML adjacency is real: README `:118` Rerun Viewer, `:372-374` "egui development
is sponsored by Rerun". Gate: `CONTRIBUTING.md:51` "Agents & LLM policy" —
`:54` human always responsible, `:56` a human reviews before undrafting, `:61`
"we reserve the right to close any PRs that cause an undue burden ... LLM slop".
PR title becomes the changelog; do not target `master`. Slowest active merge
(6-month 504.36 h). [F]

**`yewstack/yew`** — Lane: none recommended. Full-window median 1483.87 h,
last community merge 2026-08-24, last real commit 2026-08-26, recent closed PRs
mostly unmerged dependabot, 0 GFI / 0 HW. `CONTRIBUTING.md` requires
`cargo make test-flow`, nightly fmt, clippy, and a PR-template "I have added
tests". Effectively dormant for PRs. [F]

**`sycamore-rs/sycamore`** — Lane: none recommended. Last community merge
2025-12-02; all 15 most recent closed PRs are `lukechu10` MEMBER and the last 5
commits are all Luke; open community PRs #819, #824, #822 are unmerged. 80 %
MEMBER share, 1 stale GFI issue (2022), last push 2025-12 for PR activity
(`gh: repos/sycamore-rs/sycamore/pulls`). The 17.08 h median is a 2025 artifact.
[F]

## What this means for the locked langfuse focus

- langfuse baseline: 16.19 h / 56.88 % <24h / n=109 (owner baseline, `DOCS.md`).
- iced is the only repo here whose recent window roughly ties langfuse
  (6-month 14.54 h / 62.1 %, 3-month 17.67 h / 55.6 %), and it has a real
  backlog. It still loses on two counts: no AI/ML skill growth, and a
  contributor doc that warns outsiders their PR may be dismissed after months.
- Tauri baseline: 45.27 h / 34.8 % / n=46, with **signed commits required** and
  a `.changes` file mandated. No signing key is registered on this machine, so
  Tauri is blocked on identity setup — worth one line to confirm before any
  future pick.
- The locked langfuse lane has no CLA-DCO gate that needs a new credential, has
  the fastest verified outsider cut, and grows the AI/ML skill the focus is
  meant to build. Keep it.
- `DOCS.md` line 64 names "Rust Frontend is the live outsider lane" and points
  at `docs/research/2026-11-18-vllm-first-pr-candidates.md`. This check tests
  that claim against the six framework repos: the lane is real but mixed. Two
  repos (iced, dioxus) show genuine recent outsider merges; two (yew, sycamore)
  are effectively closed; egui is AI-adjacent but slow. Rust Frontend stays a
  secondary outsider lane, not the primary one. [F + I]

## Do not recommend

| Repo | Reason |
|---|---|
| `yewstack/yew` | 1483.87 h median, last community merge 2026-08-24, 0 labeled starters. |
| `sycamore-rs/sycamore` | Last community merge 2025-12-02, 80 % MEMBER, solo maintainer, 1 stale GFI. |
| `emilk/egui` for speed | 504.36 h 6-month median; LLM-slop closure rule. Keep only as AI-adjacency watch. |
| `leptos-rs/leptos` for speed | 66.18 h 6-month median and no starter backlog, despite the good AI policy. |
| dioxus #5408, #5500 | Respectively claimed by a 2026-07-21 comment and PR #5612. |
| iced #478, #286, #896; egui #3630; sycamore #465 | Unclaimed but multi-year-old; no fresh small work. |

Across all six: no CLA workflow, no DCO workflow, and branch protection returns
404 on the default branch (`gh: repos/<R>/branches/<default>/protection`). None
requires signed commits — the same gate that blocks Tauri is absent here.

## Method and caveats

- Latency = `merged_at − created_at` in hours on the 200 most recently updated
  closed PRs per repo, `gh: repos/<R>/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..2>`.
  Raw rows: `/tmp/rustui/<owner>_<repo>_prs.tsv` (columns: number, login,
  association, created_at, merged_at, title).
- Included: `author_association` in `CONTRIBUTOR`, `NONE`,
  `FIRST_TIME_CONTRIBUTOR`, `FIRST_TIMER`. Excluded: BOT/MEMBER/OWNER/
  COLLABORATOR/MANNEQUIN, `[bot]`/`dependabot`/`renovate` logins, and titles
  containing `bump`, `deps:`, `update dependency`, `upgrade` (dependency noise).
- Flags: SKEW = MEMBER+OWNER+COLLABORATOR heavy in merged set; THIN = n<5;
  NO DATA = no qualifying community merges in window.
- Recent windows filter the **same** community set by `created_at ≥ 2026-05-19`
  and `≥ 2026-08-19`. They are cuts of one dataset, not separate fetches.
- Merge latency measures responsiveness, not difficulty, quality, or prestige.
  A 14 h merge can be a typo; a 500 h merge can be an architectural change.
- Claim checks grep issue number and distinctive keywords against title+body of
  all open PRs. They prove no *open* PR references an issue; private work is
  invisible.
- vLLM source for the `DOCS.md` line 64 lane label is **missing on disk**
  (`docs/research/2026-11-18-vllm-first-pr-candidates.md` — glob found no
  match). The lane wording is taken from `DOCS.md` alone and cannot be traced
  further; flagged as a limit.
- Repo metadata (stars, language, last push, archived, open issues) from
  `gh: repos/<R>`; all six `archived: false`, all Rust.
- No target repo was modified. This report is the only file written.

## Sources

Exact read-only commands run (`gh` authenticated as `stussysenik`, 2026-11-19):

```
# metadata / last push / archived / stars / open issues / license / forks
gh api repos/<OWNER>/<REPO> --jq '[.full_name,.pushed_at,(.archived|tostring),(.language//"?"),(.stargazers_count|tostring),(.open_issues_count|tostring),(.license.spdx_id//"?"),(.forks_count|tostring)] | @tsv'

# merged PR window (2 pages)
gh api "repos/<OWNER>/<REPO>/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..2>"

# open PRs (claim checks)
gh api "repos/<OWNER>/<REPO>/pulls?state=open&per_page=100&page=<1..2>"

# exact label counts
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:issue+is:open+label:%22good+first+issue%22&per_page=1" --jq '.total_count'
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:issue+is:open+label:%22help+wanted%22&per_page=1" --jq '.total_count'

# gate docs / agent docs
gh api repos/<OWNER>/<REPO>/contents/CONTRIBUTING.md --jq '.content' | base64 -d
gh api repos/<OWNER>/<REPO>/contents/AGENTS.md --jq '.content' | base64 -d
gh api repos/leptos-rs/leptos/contents/AI_POLICY.md --jq '.content' | base64 -d
gh api repos/<OWNER>/<REPO>/contents/.github/pull_request_template.md --jq '.content' | base64 -d

# CLA / DCO / branch protection (all: no workflow / 404)
gh api repos/<OWNER>/<REPO>/contents/.github/workflows --jq '.[].name'
gh api repos/<OWNER>/<REPO>/branches/<default>/protection
```

Fetched gate docs retained under `/tmp/rustui/<owner>_<repo>_*.md` for audit.
