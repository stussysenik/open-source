# 2026-11-19 — OLAP/data-engine peers to ClickHouse: mergeability, gates, learning value

Read-only scan. No repo was cloned, forked, starred, commented on, written to, or opened as a PR. Every number below comes from `gh api` or a public doc URL fetched on 2026-11-19 and listed verbatim in [Sources](#sources). `ClickHouse/ClickHouse` was **not measured**; another agent owns it ([§ Compared with ClickHouse](#compared-with-clickhouse)).

## Answer

**Stay on langfuse.** Its outsider lane (16.19 h / 56.88 % <24 h / n=109) is faster than all six peers here; the best peer is 39 h and the best Rust peer is 74.5 h. No peer offers both a faster merge and a lower-friction first PR.

Ranked shortlist, with the load-bearing reason and cost of each:

1. `apache/arrow-rs` — largest stable outsider lane (n=154, 74.5 h, 33.77 % <24 h) and AI disclosure is allowed with human supervision. Cost: ASF ICLA; pure systems work, no AI/ML skill.
2. `apache/datafusion` — biggest usable GFI backlog (23) and AI-assisted PRs explicitly welcome. Cost: 104.5 h median and a 3-open-PR cap for outsiders.
3. `pola-rs/polars` — fast-ish 55 h median, MIT, no CLA. Cost: agents are **strictly forbidden** from the repo; first-time contributors must post an unwrapped screenshot of `make test`.
4. `duckdb/duckdb` — fastest median (39 h). Cost: an explicit ban on AI-generated PRs, 0 GFI/0 HW, and C++.
5. `apache/superset` — the only target with a constructive AI-PR guideline and required before/after screenshots. Cost: 143 h median, ICLA, and near-empty GFI (1).
6. `risingwavelabs/risingwave` — slowest by far (260 h, 0 % <24 h) with a manual CI-approval dependency. Cost: 50 GFI does not compensate for a closed-feeling lane.

## Method

- Window: the 300 most recently **updated** closed PRs per repo (3 pages × 100), flattened with `jq -s 'add'`. Only `merged_at != null` rows count.
- Literal cut: `author_association` in `{CONTRIBUTOR, NONE, FIRST_TIME_CONTRIBUTOR}`, minus `[bot]` logins and dependency/version-bump titles.
- Outsider cut: literal cut minus logins evidenced as staff/CI via profile `company`/`bio`, internal PR content, or explicit identity notes. Every exclusion is named in the [per-repo detail](#per-repo-detail) so the cut is reproducible.
- Latency = `merged_at − created_at`, rounded to integer hours **before** the median. The raw sorted arrays are printed below so the medians and percentages can be recomputed. Unrounded medians differ by <0.5 h.
- Ranking rule: outsider-lane health first (n, median, %<24 h), then AI/agent gate fit, then Rust skill transfer. A fast median with a hostile AI rule or zero GFI is demoted — the sibling report's "a fast median can be a closed lane" finding ([2026-11-19-llm-observability-repos.md § Method](2026-11-19-llm-observability-repos.md)).
- Gates: read from `CONTRIBUTING.md`, PR templates, and linked official docs. "Not found" means no such requirement exists in those public sources; it does not prove no bot appears at PR time.
- GFI/HW = open issues labeled `good first issue` / `help wanted`, counted 2026-11-19.

## Ranked table

`median merge` and `<24h` are the **outsider** cut; the literal cut is shown in parentheses. GFI/HW counts are point-in-time. Gate keys: **ICLA** = Apache ICLA (small PRs may fall under Apache-2.0 clause 5, [ASF clause text](https://www.apache.org/licenses/contributor-agreements.html)); **RV-CLA** = RisingWave Labs CLA; **AI-disclose** = AI use allowed with disclosure and human supervision; **AI-ban** = AI-generated PRs rejected; **agent-ban** = agents forbidden from repo interaction; **3-PR cap** = max 3 open non-draft PRs without write access; **screenshot** = first-time contributors must post a locally run test-suite screenshot; **fork-CI** = fork PRs need maintainer approval to run CI; **conv-title** = conventional-commit title drives changelog.

| repo | language | stars | active (last push) | median merge (h) | <24h | gates | GFI / HW | learning / AI value | verdict |
|---|---|---|---|---|---|---|---|---|---|
| `apache/arrow-rs` | Rust | 3,674 | yes (11-18 22:07Z) | **74.5** (74.5) | 33.77 % | ICLA; AI-disclose; fork-CI | 3 / 9 | Columnar/Parquet internals; pure systems. Transfers to all other OLAP peers. | **Best Rust entry.** Real n=154 lane, no agent ban, 9 HW. First PR: split Parquet reader tests (#9921, #9348). |
| `apache/datafusion` | Rust | 9,613 | yes (11-18 19:46Z) | 104.5 (80) | 18.55 % | ICLA; AI-assisted OK; 3-PR cap; conv-title; squash | 23 / 13 | SQL engine/optimizer; pure systems, adjacent to AI data stacks. | **Best GFI backlog.** First PR: rewrite escaped-regex checks in sqllogictest (#27239). Slower + PR cap. |
| `pola-rs/polars` | Rust | 40,379 | yes (11-18 21:02Z) | 55 (31) | 33.33 % | MIT, no CLA; **agent-ban**; AI-disclose; screenshot; max 1 PR; conv-title | 2 / 3 | DataFrame engine, Rust+Python; used in ML pipelines but the PR skill is systems. | **Gate-hostile.** Fast median is not worth a strict agent ban and a proof-of-work screenshot. |
| `duckdb/duckdb` | C++ | 43,165 | yes (11-18 20:56Z) | 39 (25) | 37.5 % | **AI-ban**; no CLA/DCO found; no typo PRs | 0 / 0 | OLAP engine internals; pure systems, no AI/ML. | **Fastest, wrong shape.** 0 GFI/HW and an explicit LLM-PR ban kill the entry path. |
| `apache/superset` | Python | 75,562 | yes (11-19 00:34Z) | 143 (140) | 20.41 % | ICLA; conv-title; before/after screenshots; AI-PR guideline; SIP for features | 1 / 0 | BI/visualization; closest to UI work and the only constructive AI-PR guide. | **Process-heavy.** 143 h + ICLA + SIP + near-empty GFI. |
| `risingwavelabs/risingwave` | Rust | 9,424 | yes (11-18 23:46Z) | 260 (47) | 0 % | RV-CLA; fork-CI via `/approve-run-bk`; conv-title; release note | 50 / 0 | Streaming database; pure systems, no AI/ML. | **Worst lane.** 50 GFI, but zero merges <24 h and a maintainer gating CI. |

## Per-repo detail

### 1. `apache/arrow-rs` — Rust, 3,674 stars, 752 open issues, last push 2026-11-18T22:07:57Z

- **Math check (outsider cut).** n=154; sorted integer hours: `[0,2,2,2,2,2,2,2,2,2,3,3,4,4,4,5,5,5,5,5,7,7,8,8,10,10,10,10,10,10,10,10,10,11,11,11,11,12,12,13,13,13,14,14,14,15,17,19,20,21,22,23,24,25,27,27,29,33,34,35,35,35,37,39,43,45,51,51,53,57,57,59,64,65,66,70,74,75,75,80,82,84,92,97,98,100,101,102,103,105,106,108,113,113,122,123,124,130,135,138,140,140,145,145,149,155,157,167,168,181,181,184,190,191,195,196,197,200,202,202,203,204,225,234,239,253,265,268,268,270,270,287,291,292,393,401,534,600,640,666,671,692,696,719,748,820,844,1039,1224,1236,1255,1271,1641,1715]`. n is even, so median = (74+75)/2 = **74.5 h**; 52/154 = **33.77 %** under 24 h. Last outsider merge 2026-11-18T02:18:21Z.
- **Literal cut** identical (n=154) — no staff cluster dominated the window, which is why this lane is the most trustworthy here.
- **Gates.** ASF `CONTRIBUTING.md` lines 2-4 carry the Apache license/CLA header ([source](https://github.com/apache/arrow-rs/blob/main/CONTRIBUTING.md)); §AI Generated Submissions (lines 349-365) requires disclosing AI use, debugging/owning the change, matching style, and splitting large PRs ([source](https://github.com/apache/arrow-rs/blob/main/CONTRIBUTING.md#L349)). PR template lines 70-75 add an "AI usage disclosure" section ([source](https://github.com/apache/arrow-rs/blob/main/.github/pull_request_template.md)). Fork PRs to `main` run Rust CI in the contributor's own fork to save ASF runner time (CONTRIBUTING.md:65-82). No DCO or signed-commit requirement found.
- **Entry points.** 3 GFI / 9 HW. GFI #9921 "Improve parquet ArrayReaderBuilder tests" (2026-05-05) and #9348 "Split up Parquet async reader tests" (2026-02-03) are test/refactor shapes with existing comments; #11032 "Split remaining cast implementations out of cast/mod.rs" (2026-09-09) is a contained structural change ([issues](https://github.com/apache/arrow-rs/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)).
- **Plausible first PR / learning value.** A Parquet test split or cast refactor is small and reviewable. It grows real columnar-format and Rust skill that transfers to DataFusion, Polars, and duckdb, but it stays **pure systems work** — no AI/ML skill.

### 2. `apache/datafusion` — Rust, 9,613 stars, 2,413 open issues, last push 2026-11-18T19:46:43Z

- **Math check (outsider cut).** n=124; sorted integer hours median pair = (100+109)/2 = **104.5 h**; 23/124 = **18.55 %** under 24 h. Last outsider merge 2026-11-18T19:46:43Z (the repo's last push). Literal cut n=160, median 80 h, 25 % under 24 h.
- **Exclusions (evidence).** `alamb` (33 merges; profile `@influxdata`, Staff Engineer, Apache Arrow/DataFusion/Parquet PMC) and `comphead` (Apache Software Foundation / DataFusion PMC). Both are committer-level identities, not outsiders.
- **Gates.** ASF ICLA. `CONTRIBUTING.md:8-11` requires "meaningful, task-specific human supervision" and rejects fully autonomous agents ([source](https://github.com/apache/datafusion/blob/main/CONTRIBUTING.md)); the [AI Policy](https://datafusion.apache.org/contributor-guide/ai-policy.html) is the detail. Contributor guide: open contribution with no assignment restriction (`take`/`untake`), users without write access limited to **3 open non-draft PRs**, commits squashed on merge, changelog generated from conventional-commit titles/labels, committers trigger CI for new contributors, and a 24 h delay for "major" PRs while "minor" ones (docs, small bug fixes, build changes) may merge sooner ([source](https://datafusion.apache.org/contributor-guide/index.html)). "We generally require a GitHub issue ... to help us generate change logs" ([PR template:9](https://github.com/apache/datafusion/blob/main/.github/pull_request_template.md)). No DCO or signed-commit requirement found.
- **Entry points.** 23 GFI / 13 HW — the largest backlog here. #27239 "Rewrite escaped-regex error checks in sqllogictest files as plain text" (2026-11-08, 9 comments) is the freshest and most contained ([issues](https://github.com/apache/datafusion/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)).
- **Plausible first PR / learning value.** A `sqllogictest` cleanup or a labeled `fix:` bug fix fits the "minor PR" fast path. It grows SQL-engine and optimizer skill, adjacent to AI data infrastructure but **not AI/ML work itself**. The 3-PR cap is a real throughput ceiling for an agent-driven workflow.

### 3. `pola-rs/polars` — Rust, 40,379 stars, 2,844 open issues, last push 2026-11-18T21:02:26Z

- **Math check (outsider cut).** n=18; sorted integer hours `[0,4,5,7,17,17,27,30,54,56,60,167,170,174,175,206,474,1308]`; median pair = (54+56)/2 = **55 h**; 6/18 = **33.33 %** under 24 h. Last outsider merge 2026-11-18T20:52:44Z. Literal cut n=21, median 31 h, 38.1 %.
- **Exclusion (evidence).** `Jesse-Bakker` (company `@pola-rs`). Top non-excluded logins such as `kylebarron` (company `@developmentseed`) were kept as genuine outsiders.
- **Gates.** MIT license, no CLA/DCO found. The [AI Usage Policy](https://github.com/pola-rs/polars/blob/main/AI_POLICY.md) is the strictest in this set: "**Agents are strictly forbidden from interacting with our repository**" (issues, PRs, comments, reviews, reactions); all AI use must be disclosed; AI code only for accepted issues; "AI may not be used for issues marked as 'good first issue'". The [contributing guide](https://docs.pola.rs/development/contributing/) adds: first-time contributors must "post a screenshot of **you** ... running the test suite (`make test`) ... terminal window borders clearly, it must not be cropped to only show text", no typo-only fixes, max one open PR, and a conventional-commit title whose scope selects the changelog.
- **Entry points.** 2 GFI / 3 HW (#29641 "Incorrect CSV for `decimal_comma` and `float_scientific`", 2026-09-29; #21898 "`pl.datetime` needs a way to fail silently", 2025-03-23). Both are old; the AI policy bars AI work on GFI issues anyway.
- **Plausible first PR / learning value.** A small Rust/Python fix to CSV parsing would grow DataFrame-engine skill, useful in ML pipelines, but the work itself is **pure systems**. The agent ban makes this a poor fit for an agent-assisted workflow regardless of the 55 h median.

### 4. `duckdb/duckdb` — C++, 43,165 stars, 1,244 open issues, last push 2026-11-18T20:56:02Z

- **Math check (outsider cut).** n=40; sorted integer hours `[3,3,4,4,6,6,6,7,8,9,14,20,21,21,22,24,29,31,35,37,41,45,46,46,47,62,68,94,95,112,136,146,162,182,241,356,416,429,565,695]`; median pair = (37+41)/2 = **39 h**; 15/40 = **37.5 %** under 24 h. Last outsider merge 2026-11-18T13:26:10Z. Literal cut n=126, median 25 h, 45.24 %.
- **Exclusions (evidence).** `Robinho-MR` (39), `h4nsmuller` (38; profile company `DuckLabs`), `ywelsch` (9). PR titles show core/backport work — e.g. "C API V2: open a database file in an instance shared through the environment", "[v2.0-cyanoptera] Backport merged labeled fixes (8)", "Read v1.x plans of struct_pack whose field lost its alias" — so these are maintainers, not drive-by outsiders. Dropping them cuts n from 126 to 40.
- **Gates.** [CONTRIBUTING.md:131-133](https://github.com/duckdb/duckdb/blob/main/CONTRIBUTING.md#L131): "Please do not submit pull requests generated by AI (LLMs). Reviewing such PRs puts a considerable burden on the maintainers." Line 34: "Please refrain from opening pull requests to fix minor typos." No CLA, DCO, or signed-commit requirement found; no PR template in `.github/`.
- **Entry points.** **0 GFI / 0 HW** — no labeled starter backlog at all.
- **Plausible first PR / learning value.** The fast median reflects a maintainer-adjacent lane, not an open door: the AI ban and zero GFI leave no sanctioned first PR for this workflow. Even if one existed, the skill would be C++ OLAP-engine internals — **pure systems**, no AI/ML.

### 5. `apache/superset` — Python, 75,562 stars, 697 open issues, last push 2026-11-19T00:34:16Z

- **Math check (outsider cut).** n=49; sorted integer hours median element = **143 h** (odd n); 10/49 = **20.41 %** under 24 h. Last outsider merge 2026-11-18T23:44:00Z. Literal cut n=67, median 140 h, 17.91 %.
- **Exclusion (evidence).** `aminghadersohi` (18; profile company `Preset.io`).
- **Gates.** [Contributor overview:146](https://github.com/apache/superset/blob/master/docs/developer_docs/contributing/overview.md) requires a signed ASF ICLA. [AI-assisted PR guideline](https://github.com/apache/superset/blob/master/docs/developer_docs/contributing/ai-pr-guideline.md) is constructive but demanding: request and be assigned a `good first issue`, deploy and test locally as a user, include before/after screenshots for UI changes, run an adversarial AI review of your own code, and write the PR in your own voice. [Submitting PR](https://github.com/apache/superset/blob/master/docs/developer_docs/contributing/submitting-pr.md): conventional commits, tests passing locally, conventional-commit title. [Guidelines](https://github.com/apache/superset/blob/master/docs/developer_docs/contributing/guidelines.md): non-trivial changes need a `#SIP` approved before merge; missing UI screenshots earn a `need:screenshot` label and no review. PR template requires before/after screenshots and testing instructions. No signed-commit requirement found.
- **Entry points.** 1 GFI / 0 HW.
- **Plausible first PR / learning value.** A small dashboard/SQL Lab UI fix is the only realistic shape; it would grow Python/React and BI skill and the before/after screenshot rule matches our own design contract — but 143 h median plus ICLA, SIP, and a nearly empty GFI backlog make it a slow path. No AI/ML skill.

### 6. `risingwavelabs/risingwave` — Rust, 9,424 stars, 1,855 open issues, last push 2026-11-18T23:46:34Z

- **Math check (outsider cut).** n=17; sorted integer hours `[24,29,88,112,119,128,153,209,260,261,420,646,1237,1323,1818,1836,6654]`; median element = **260 h** (odd n); **0/17 = 0 %** under 24 h — the minimum is exactly 24 h. Last outsider merge 2026-11-18T05:36:33Z. Literal cut n=196, median 47 h, 38.27 %.
- **Exclusions (evidence).** `risingwave-ci` (35; CI/cherry-pick bot with duplicate titles like "fix(cdc): escape identifiers in external table snapshot queries (#27606)"), `chenzl25`, `yuhao-su` (Singularity Data), `zwang28`, `Li0k`, `anlowee` (RisingWave Labs), `wenym1` (`@risingwavelabs`), `maybe-vibe` (bio "another identity of @xiangjinwu"), `howenyap`, `xiangjinwu`. This is the largest staff/bot cluster in the set — the literal 47 h is almost entirely internal traffic.
- **Gates.** [Contribution guidelines](https://risingwavelabs.github.io/risingwave/contributing.html): "Contributors will need to sign RisingWave Labs' CLA"; fork PRs do not auto-run Buildkite — a trusted maintainer must comment `/approve-run-bk`, and approval must be repeated after every push; titles must start with `feat:`, `fix:`, `doc:`, `refactor:`, etc. PR template asks for a release note when the change affects users. No DCO or signed-commit requirement found. No AI policy found in CONTRIBUTING, PR template, or the developer guide.
- **Entry points.** 50 GFI — largest raw count in the set — but 0 HW. GFI #27060 (2026-09-11, 0 comments) is a deep streaming-state bug, not a first-PR shape; #26236 (webhook GET handshake) and #25828 (SQL Server CDC silent loss) are similarly substantive.
- **Plausible first PR / learning value.** A small `doc:` or `fix:` change is theoretically possible, but a 260 h median, zero sub-24 h merges, and manual CI approval mean no usable outsider lane. Streaming-database work is **pure systems**, no AI/ML.

## Compared with ClickHouse

**ClickHouse was not measured.** No `gh api` call, doc fetch, or latency computation was run against `ClickHouse/ClickHouse`, and no claim about its merge speed, gates, or GFI backlog is made here. The research brief assigns that repo to another agent; this file covers only the six named peers. Do not read the ranking above as a clickhouse-versus-peer comparison — it is a peer-only ranking.

## What this means for the locked langfuse focus

- The locked baseline is unchanged: langfuse `16.19 h / 56.88 % <24 h / n=109`, recomputed with this same method in the sibling report ([2026-11-19-llm-observability-repos.md § Answer](2026-11-19-llm-observability-repos.md)). Every peer here is slower: best outsider median 39 h (duckdb), best Rust 74.5 h (arrow-rs).
- Gate friction is also higher here. Four of six carry a CLA (three ASF ICLA + RisingWave's own), three restrict AI/agent work (Polars agent ban, DuckDB AI-PR ban, DataFusion no-fully-autonomous rule), one caps outsiders at 3 open PRs, and one gates fork CI behind a maintainer command. Langfuse has none of those in the sibling audit.
- The Tauri baseline (`45.27 h / 34.8 % / n=46`, signed commits required, `.changes` file required) is a reminder that this machine has **no signing key registered**. That is a blocker for Tauri-style targets; it is not a gate in any of these six (no DCO or signed-commit requirement found in their public CONTRIBUTING files or PR templates). Switching focus to one of them would trade a known signing blocker for a 2–16× slower merge and, for four of them, a CLA.
- Recommendation: keep the langfuse focus. If the owner wants Rust systems learning specifically, `apache/arrow-rs` is the fallback — its n=154 lane is the least likely to be a staff artifact — at the price of ~4.6× the median latency and an ASF ICLA.

## Limits

- 300 most recently updated closed PRs per repo, not full history; medians move with the window.
- `merged_at − created_at` measures responsiveness, not time to first review, review depth, or time from first review to merge.
- Staff classification uses profile `company`/`bio`, internal PR titles, and explicit identity notes. It is evidence-based but still judgment; outsider n shrinks hard for Polars (18), RisingWave (17), and DuckDB (40), so those medians have wide error bars.
- Gate findings come from public CONTRIBUTING files, PR templates, and linked docs. CLA bots and title checkers can appear on a PR without being documented there; no PR was opened to test that.
- GFI/HW counts and "last push" are point-in-time (2026-11-19) and go stale.
- Rounding to integer hours before the median shifts medians by <0.5 h versus the unrounded calculation.
- No ClickHouse data is included by design; another agent owns that repo.

## Sources

All commands run 2026-11-19 from `stussysenik` via `gh auth status`. Paths are relative to each repo unless a URL is given.

```sh
# metadata: full_name, pushed_at, stars, open issues, language, archived
gh api repos/<OWNER>/<REPO> \
  --jq '[.full_name,.pushed_at,(.stargazers_count|tostring),(.open_issues_count|tostring),(.language//"?"),(.archived|tostring)] | @tsv'
# all six returned archived=false

# merge window: 3 pages × 100 most-recently-updated closed PRs
gh api "repos/<OWNER>/<REPO>/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..3>"
# saved as /tmp/olap/<repo>_p{1,2,3}.json

# literal cut + outsider cut (jq -s to flatten pages; $ex is the named exclusion regex)
def hr: (((.merged_at|fromdateiso8601)-(.created_at|fromdateiso8601))/3600 | round);
def is_bot: .user.login|test("bot|\\[bot\\]";"i");
def is_dep: .title|test("dependabot|renovate|bump|deps|version bump";"i");
def qual: select(.merged_at!=null)
        | select(.author_association=="CONTRIBUTOR" or .author_association=="NONE" or .author_association=="FIRST_TIME_CONTRIBUTOR")
        | select(is_bot|not) | select(is_dep|not)
        | select(.user.login|test($ex;"i")|not);
def med: sort | if length==0 then null elif (length%2)==1 then .[(length/2|floor)]
         else ((.[(length/2)-1]+.[length/2])/2) end;
add | [.[]|qual|hr] as $h
| {n:($h|length), median_h:($h|med),
   p24:($h|map(select(. < 24))|length)/($h|length)*100*100|round/100,
   hours:($h|sort)}
jq -s -c --arg ex '<exclusions>' -f /tmp/olap/final.jq <repo>_p{1,2,3}.json

# exclusions used (literal cut: $ex = a string matching no login)
# datafusion  : alamb|comphead
# duckdb      : h4nsmuller|Robinho-MR|ywelsch
# polars      : Jesse-Bakker
# risingwave  : risingwave-ci|chenzl25|yuhao-su|zwang28|Li0k|anlowee|wenym1|maybe-vibe|howenyap|xiangjinwu
# arrow-rs    : (none)
# superset    : aminghadersohi

# affiliation evidence
gh api users/<login> --jq '{login,company,bio}'

# GFI / HW counts
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:issue+is:open+label:%22good+first+issue%22&per_page=1" --jq '.total_count'
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:issue+is:open+label:%22help+wanted%22&per_page=1" --jq '.total_count'
# datafusion 23/13 · duckdb 0/0 · polars 2/3 · risingwave 50/0 · arrow-rs 3/9 · superset 1/0

# GFI issue titles
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:issue+is:open+label:%22good+first+issue%22&per_page=4" \
  --jq '.items[] | "\(.number)\t\(.title)\t\(.created_at)"'

# gate files
gh api repos/<OWNER>/<REPO>/contents/CONTRIBUTING.md --jq '.content' | base64 -d
gh api repos/<OWNER>/<REPO>/contents/.github/pull_request_template.md --jq '.content' | base64 -d
```

Official docs fetched:

- [ASF contributor agreements (ICLA/CCLA)](https://www.apache.org/licenses/contributor-agreements.html)
- [ASF legal — generative-tooling guidance](https://www.apache.org/legal/generative-tooling.html) (linked from arrow-rs CONTRIBUTING.md:363-364)
- [DataFusion contributor guide](https://datafusion.apache.org/contributor-guide/index.html) and [AI policy](https://datafusion.apache.org/contributor-guide/ai-policy.html)
- [Arrow developer overview — AI-generated code](https://arrow.apache.org/docs/dev/developers/overview.html#ai-generated-code) (linked from arrow-rs CONTRIBUTING.md:351-353)
- [Polars contributing guide](https://docs.pola.rs/development/contributing/) and [AI_POLICY.md](https://github.com/pola-rs/polars/blob/main/AI_POLICY.md)
- [RisingWave contribution guidelines](https://risingwavelabs.github.io/risingwave/contributing.html)
- [Superset contributor overview](https://github.com/apache/superset/blob/master/docs/developer_docs/contributing/overview.md), [AI-assisted PR guideline](https://github.com/apache/superset/blob/master/docs/developer_docs/contributing/ai-pr-guideline.md), [submitting PR](https://github.com/apache/superset/blob/master/docs/developer_docs/contributing/submitting-pr.md), [guidelines](https://github.com/apache/superset/blob/master/docs/developer_docs/contributing/guidelines.md)
- DuckDB [CONTRIBUTING.md](https://github.com/duckdb/duckdb/blob/main/CONTRIBUTING.md)
