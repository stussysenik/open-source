# 2026-11-19 — pasted link list as contribution targets: Rust / ClickHouse pass

Read-only evaluation. No repo was cloned, forked, starred, commented on, or written to.
All numbers come from `gh api` REST calls run on 2026-11-19, listed verbatim in [Sources](#sources).
This file is the Rust/ClickHouse-first deliverable; non-Rust targets from the original
list are deferred and not scored here.

## Answer

No Rust target beats a second `langfuse/langfuse` PR — not on merge speed, not on AI/ML skill growth.

Every target below is systems work: compilers, runtimes, a terminal emulator, a database engine.
None of them builds the AI/ML exposure the owner is after.
The fastest of them (`warp`, 21.15 h median) is still slower than langfuse (16.19 h / 56.88 % <24 h / n=109)
and carries more process friction (issue-first, spec PR, changelog entry, agent review).

Rust shortlist, ranked by usefulness to this owner (best first):

1. `warpdotdev/warp` — fastest Rust merge lane (21.15 h / 54.1 %), but pure terminal/systems Rust and heavy process.
2. `ClickHouse/ClickHouse` — real 46-issue help-wanted backlog, but 49.03 h median, C++ core, CLA, staff-heavy lane.
3. `denoland/deno` — Rust runtime, but 124.45 h median and its starter lane is JS/TS, not Rust.
4. `oxcaml/oxcaml` — 168.48 h median, OCaml compiler, not a Rust repo at all.

Signing-key blocker: no GPG/commit-signing key is registered on this machine.
None of these four requires signed commits, so the blocker does not gate them.
It does gate `tauri` (signed commits required), and the owner's own lock keeps Tauri behind
both a merged langfuse PR and a registered key. Tauri stays blocked; these four are not.

## Method

- 300 most-recently-updated closed PRs per repo (`state=closed&sort=updated&per_page=100`, pages 1–3), deduped by number.
- Keep only `merged_at != null` and `author_association` in `CONTRIBUTOR` / `NONE` / `FIRST_TIME_CONTRIBUTOR`.
- Drop bots and maintenance noise: regex on login and title for
  `\[bot\]|bot$|robot|^robot-|dependabot|renovate|github-actions|imgbot|codecov|pre-commit|stale|backport|cherry.?pick`,
  plus title regex `bump |chore\(deps|deps:|update dependency|version bump|bumping |upgrade dependency|pin dependency`.
- Latency = `merged_at - created_at` in hours. Report median, % under 24 h, and the full raw hour list.
- Starter labels = open-issue search counts for `good first issue` and `help wanted`.
- Gates = primary contribution docs fetched from each repo via the raw contents API.

Caveat on `CONTRIBUTOR`: GitHub assigns it to prior contributors, not just outsiders.
ClickHouse in particular logs staff and robots as `CONTRIBUTOR`; that skew is called out per repo.

## Rust / systems targets

### warpdotdev/warp

- Language / stars / last push: Rust / 66,058 / 2026-11-18T23:53:09Z (default branch `master`).
- Community merges: n=109, median **21.15 h**, **54.1 %** under 24 h.
- Raw hours:
  `0.1,0.3,0.4,0.4,0.4,0.4,0.5,0.5,0.5,0.6,0.6,0.7,0.7,0.8,0.8,0.9,0.9,1.0,1.0,1.3,1.5,1.6,1.6,1.6,1.7,1.9,1.9,2.0,2.2,2.3,2.6,2.9,2.9,3.1,3.2,3.2,3.5,3.9,4.1,4.6,4.7,5.1,8.6,12.9,14.6,15.2,15.3,16.2,17.0,17.5,18.2,18.4,18.6,19.2,21.2,21.2,21.4,21.6,23.5,24.8,25.8,27.7,28.3,29.2,29.4,29.8,30.4,31.1,31.4,39.2,41.4,43.2,46.9,47.1,48.7,58.5,63.5,65.4,72.2,75.7,77.5,88.7,90.4,92.0,93.2,95.3,97.2,100.5,124.9,140.4,162.7,163.8,190.7,191.7,213.6,269.9,283.2,438.9,599.2,613.0,613.2,613.5,614.2,629.1,631.2,634.7,634.8,636.1,650.4`
- Starter labels: `good first issue` 0, `help wanted` 0.
- Gates (from `CONTRIBUTING.md`):
  - Issue-first for everything; bug fixes can go straight to a code PR once actionable.
  - Features require a spec PR first (`specs/GH<n>/product.md` + `tech.md`), gated by `ready-to-spec` → `ready-to-implement`.
  - Readiness labels are not assignments; `warp:reserved-internal` issues reject contributor PRs.
  - Changelog entry required (`CHANGELOG-NEW-FEATURE` / `CHANGELOG-IMPROVEMENT` / `CHANGELOG-BUG-FIX`); omit only for docs/refactor.
  - `./script/presubmit` must pass; PR template required.
  - Review is agent-first: Oz auto-reviews, then a Warp SME; `/warp-agent-review` up to 3 times; external PRs with requested changes auto-close if stale.
  - AI/coding agents explicitly allowed (Claude Code, Codex, Gemini CLI, etc.); expectation is you talk to maintainers as a human, not via an agent.
  - No CLA, DCO, or signed-commit requirement found. Contributor Covenant v2.1 code of conduct only.
- Skill verdict: pure systems Rust (terminal emulator, `crates/integration/` end-to-end coverage).
  No AI/ML surface. Fast lane is real but the issue-first + spec + changelog + Oz friction makes it a poor first PR for this owner.

### ClickHouse/ClickHouse

- Language / stars / last push: C++ / 50,997 / 2026-11-19T00:30:51Z (default branch `master`).
- Community merges (bots and backports removed): n=45, median **49.03 h**, **35.6 %** under 24 h.
  - Literal `CONTRIBUTOR` only: n=44, median 48.72 h, 36.4 %.
  - Earlier bot-contaminated pass read 11.59 h — discard it. `robot-ch-test-*` / `robot-clickhouse-ci-*`
    accounts were logged as `CONTRIBUTOR` and dominated the fast tail.
- Raw hours (filtered):
  `3.6,4.8,6.1,9.9,9.9,10.2,10.5,10.9,15.4,15.8,16.8,17.8,21.7,22.1,23.2,23.4,24.2,28.8,33.9,33.9,36.8,48.4,49.0,55.5,68.7,96.1,102.2,121.6,129.7,130.6,146.5,169.4,183.6,223.3,286.4,336.0,563.8,617.8,657.3,848.3,955.3,1074.3,1225.4,1491.2,2883.4`
- Starter labels: `good first issue` 0, `help wanted` **46** (the only real backlog among the four).
- Gates:
  - CLA required: a bot asks the first-time PR author to sign the ClickHouse Individual CLA. Corporate CLA optional.
  - `AI_POLICY.md`: AI use welcome, **no disclosure required**. Must filter slop, review generated code,
    understand the codebase, and must not use AI to automate replies to maintainers.
  - No DCO, signed-commit, or changelog-file requirement found in `CONTRIBUTING.md`.
- Affiliation skew (why the median flatters outsiders): many `CONTRIBUTOR` merges are staff.
  Verified via `gh api users/<login>`: `@Manerone` and `@bharatnc` = ClickHouse Inc,
  `@Diskein`, `@kolsha`, `@shasts` = @ClickHouse, `@cv4g`, `@fkastrati` = ClickHouse.
  Genuine outsiders are rare — `@lazerg` (lazerg.uz, "Open to offers") had several fast C++ type/range fixes
  (#132299 10.2 h, #132295 10.5 h, #132294 10.9 h). `@lucacasonato` is ex-Deno core.
- Skill verdict: C++ database engine. Pure systems work, no AI/ML surface.
  The 46 help-wanted issues are the one tractable entry point, but core merges need deep C++ and the CLA.

### denoland/deno

- Language / stars / last push: Rust / 109,040 / 2026-11-17T15:55:36Z (default branch `main`).
- Community merges: n=39, median **124.45 h**, **15.4 %** under 24 h.
- Raw hours:
  `2.6,7.5,8.2,13.2,13.3,16.7,30.2,30.9,34.3,41.0,44.8,58.8,67.8,70.1,71.1,76.4,78.1,109.8,122.1,124.5,137.8,144.8,146.8,151.5,161.1,162.6,168.4,233.2,240.6,262.3,292.5,302.1,376.0,453.5,502.0,624.4,958.3,1173.5,2193.5`
- Starter labels: `good first issue` 0, `help wanted` 0.
- Gates (from `.github/CONTRIBUTING.md`):
  - **AI disclosure mandatory** in the PR description. No penalty for AI use, but suspected undisclosed AI gets rejected.
  - Spam rule: multiple low-substance AI-looking issues/PRs/comments can get the account banned.
  - Build/test tool is `./x`; Rust toolchain pinned in `rust-toolchain.toml`.
  - No CLA, DCO, signed-commit, or changelog-file requirement found.
- Deno's Rust-relevant path: the repository is Rust, but CONTRIBUTING.md explicitly steers first-timers to
  the **JavaScript/TypeScript Node.js compatibility layer** (JS/TS modules, `node-test-viewer` results) as
  the good place to start. That is the lowest-friction lane, and it is TS, not Rust.
  The Rust runtime itself (CLI, core) had only 39 community merges in the sample at a 124.45 h median —
  a cold lane for a first PR.
- Skill verdict: systems work. Rust runtime internals or Node-compat TS. Neither builds AI/ML exposure.
  Worst speed-to-merge of the tractable repos here.

### oxcaml/oxcaml

- Language / stars / last push: OCaml / 942 / 2026-11-19T00:14:37Z (default branch `main`).
- Classification: **not a Rust repo**. It is the OCaml compiler with Rust-like borrow checking (Oxide/OCaml).
  Included because it was on the owner's list as "Rust-adjacent"; treat it as compiler work in OCaml.
- Community merges: n=208, median **168.48 h**, **11.5 %** under 24 h.
- Raw hours:
  `6.4,6.9,7.5,7.6,8.0,8.2,8.6,8.7,9.0,9.0,9.5,9.7,10.0,10.3,10.4,10.8,12.4,17.8,20.6,21.3,21.5,21.8,22.1,23.8,24.1,24.3,24.8,24.8,25.3,25.6,26.0,26.8,27.9,28.7,28.8,31.2,31.3,31.4,34.1,34.8,34.9,36.4,44.6,46.1,50.0,51.7,52.5,58.1,59.1,61.6,64.2,64.2,64.7,64.8,64.8,64.8,65.0,67.3,69.5,72.3,76.6,78.7,78.8,79.2,81.8,81.9,82.3,94.3,94.4,97.0,98.6,99.2,100.7,100.8,104.4,105.3,112.6,114.3,117.8,120.2,122.0,122.2,122.5,123.1,124.2,126.8,128.4,130.6,130.6,135.8,136.6,142.1,145.5,145.7,147.3,148.0,149.2,151.1,153.1,162.5,166.7,167.0,167.1,167.5,169.5,193.7,194.1,195.1,195.3,217.5,225.0,233.5,234.6,237.8,239.1,245.8,256.6,267.6,282.7,286.6,288.6,288.6,305.8,307.6,311.6,317.5,321.1,339.3,345.0,346.8,347.2,357.2,359.4,360.9,362.1,362.8,364.7,370.2,374.1,377.3,380.2,382.6,403.9,408.1,409.8,410.0,421.2,431.9,433.9,436.8,437.3,442.5,457.1,465.4,480.9,484.9,487.7,498.1,501.6,502.6,504.2,514.8,524.3,532.2,533.6,557.3,560.5,580.7,622.8,623.3,641.4,641.4,641.4,647.3,650.2,653.0,694.1,739.5,739.5,739.5,740.0,766.8,781.2,817.9,827.4,839.1,887.0,892.5,905.9,962.6,983.3,1002.0,1011.7,1166.7,1185.8,1189.5,1203.2,1264.2,1368.1,1422.6,1487.6,1510.7,1568.0,1659.9,1834.2,2736.8,3355.9,4031.0`
- Starter labels: `good first issue` 0, `help wanted` 0.
- Gates: no `CONTRIBUTING.md` at any tested path. `AGENTS.md` requires
  `make -s boot-compiler`, `make -s test`, `make -s fmt`, and Merlin sync. Org has no Rust repos.
- Skill verdict: OCaml compiler internals. Pure systems work, slowest lane of the four, worst starter support.
  Not a viable AI/ML or Rust path.

## Comparison to the recorded Rust figures

Owner-provided figures (not verifiable from any file in this repo — see Limits):

| Repo | Median | % <24 h | n | Good first issue |
|---|---|---|---|---|
| tauri | 45.27 h | 34.8 % | 46 | 0 |
| oxc | 42.01 h | — | — | 0 |
| biome | 85.17 h | — | — | 0 |
| uv | 49.14 h | — | 1 | 0 |
| warp (this pass) | 21.15 h | 54.1 % | 109 | 0 |
| ClickHouse (this pass) | 49.03 h | 35.6 % | 45 | 0 (46 help wanted) |
| deno (this pass) | 124.45 h | 15.4 % | 39 | 0 |
| oxcaml (this pass) | 168.48 h | 11.5 % | 208 | 0 |

Read: `warp` is the only one of the four that beats the recorded Rust set on speed.
It is faster than tauri (21.15 h vs 45.27 h) and far faster than biome/uv.
But it is still slower than a second langfuse PR (16.19 h / 56.88 %), and it is pure systems Rust.
ClickHouse's 49.03 h sits between oxc and biome — no speed win. deno and oxcaml are non-starters.

## Blunt verdict

- No Rust target beats a second langfuse PR on the two things the owner cares about: merge probability and AI/ML skill growth.
- Signing key: none registered. This does not block these four (no signed-commit requirement found).
  It blocks `tauri`, and the owner already gated Tauri behind a merged langfuse PR plus that key.
- If the owner insists on a Rust PR anyway, `warp` is the only defensible pick on speed, and it is still systems work with a spec/changelog/Oz process tax. Treat it as Rust practice, not AI/ML exposure.
- Keep the langfuse lock until #20456 merges. It is still open (state `open`, `merged=false`, last updated 2026-11-18T23:57:40Z).

## Limits / unverified claims

- The four comparison figures (tauri 45.27 h / 34.8 % / n=46; oxc 42.01 h; biome 85.17 h; uv 49.14 h / n=1)
  are owner-provided. No file in this repo contains them. `targets/merge-speed.csv` has no rows for these repos.
  Treated as given, not independently verified.
- `author_association == CONTRIBUTOR` overcounts insiders (ClickHouse staff, robot accounts). Filtered as described, but residual skew is possible.
- Latency is `merged_at - created_at`; it does not measure time from first review or from requested-changes resolution.
- `photocraft` appeared in the broader list at 80,305 stars / 14,172 forks with a very recent push — anomalous and not investigated here.
- Starter-label counts are point-in-time (2026-11-19) and change as issues are triaged.
- No `DOCS.md` or `JOURNAL.md` was edited, per the task scope. No clone, fork, star, comment, PR, commit, or push occurred.

## Sources

Primary `gh api` calls (all 2026-11-19):

- `gh api repos/<repo>` — language, stargazers_count, pushed_at, default_branch.
- `gh api "repos/<repo>/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..3>"` — merged PRs, filter and timing as in Method.
- `gh api "search/issues?q=repo:<repo>+is:issue+is:open+label:%22<label>%22&per_page=1" --jq '.total_count'` — starter labels.
- `gh api repos/<repo>/contents/<FILE> -H 'Accept: application/vnd.github.raw'` — `CONTRIBUTING.md`, `.github/CONTRIBUTING.md`, `AI_POLICY.md`, `AGENTS.md`, `README.md`.
- `gh api users/<login> --jq '[.login,(.company//"?"),(.bio//"?")]|@tsv'` — affiliation checks.
- `gh api repos/langfuse/langfuse/pulls/20456 --jq '[.state,(.merged|tostring),(.merged_at//"?"),(.updated_at)]|@tsv'` — live PR state.
- `gh api orgs/oxcaml/repos --jq '.[] | [.name,.language,(.stargazers_count|tostring)] | @tsv'` — no Rust repos in org.
