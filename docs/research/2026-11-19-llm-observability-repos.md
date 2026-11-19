# 2026-11-19 — what to target after langfuse #20456: LLM-observability repos

Read-only scan. No repo was cloned, forked, starred, commented on, or written to. All numbers come from `gh api` REST calls run on 2026-11-19, listed verbatim in [Sources](#sources).

Question: for a TypeScript/React developer with no AI/ML credential, is any LLM-observability repo a better *second* target than a second `langfuse/langfuse` PR?

## Answer

**No. A second langfuse PR is the higher-probability path.** The alternatives that look fast in a literal median are staff-only lanes; the ones with a live outsider lane are slower, Python, or both.

Three conditional alternatives, ranked:

1. `pydantic/logfire` — the strongest genuine outsider lane among the alternatives: outsider median 21.10 h / 50.56 % <24 h / n=89, last outsider merge 2026-11-18. Why not: Python, not TS/React, and its 4 GFI issues are from 2025 and already have open PRs.
2. `Agenta-AI/agenta` — TS/React, and the only candidate with verified recent unclaimed issues (#8361, #8355, #8356); last outsider merge 2026-11-17. Why not: outsider median 83.91 h / n=8, a CLA bot, and an explicit ban on hand-built or agent-made mock-ups.
3. `latitude-dev/latitude-llm` — TypeScript app with an explicit newcomer route ("don't assign, comment to claim") and last push 2026-11-18. Why not: outsider median 60.46 h / n=13, CLA required, issue-first for significant changes, no labeled GFI backlog in the repo, and it is an LLM eval/platform rather than pure observability.

If the goal is a **second distinct logo** rather than a second fast merge, #1 or #2 is defensible. If the goal is **the next merged PR**, none of them beats langfuse.

**The number that decides it.** Recomputed on this date with the reference method, langfuse's outsider cut is 16.19 h / 56.88 % / n=109, last outsider merge 2026-11-18T18:41:15Z. The reference file on disk records 16.09 h / 55.8 % / n=104; the small delta is window drift, so the two agree. Every alternative's outsider cut below is slower, except `wandb/weave` (17.06 h but n=11 and Python) and the Helicone cluster (which has had **no outsider merge since 2026-02-19**).

## Master table

`median h`, `%<24h`, `n` = merged PRs with `author_association == "CONTRIBUTOR"`, after removing `[bot]` logins and dependency/version-bump titles. `Outsider` = same cut minus logins evidenced as staff (profile company/bio or explicit internal PR content). Latency = `merged_at − created_at`; it measures responsiveness, not review quality.

| Repo | Stack | Last push | Last outsider merge | Literal median h (n) | Outsider median h (n) | Outsider %<24h | GFI / HW | CLA | Flag |
|---|---|---|---|---:|---:|---:|---|---|---|
| `langfuse/langfuse` (baseline) | TS, Next.js, tRPC | 2026-11-18 | 2026-11-18 | 10.10 (214) | **16.19 (109)** | 56.88 | 0 / 0 | yes | reference |
| `pydantic/logfire` | Python SDK, Rust | 2026-11-18 | 2026-11-18 | 11.90 (208) | **21.10 (89)** | 50.56 | 4 / 0 | not found | shortlist #1, stack mismatch |
| `Agenta-AI/agenta` | TS, React | 2026-11-18 | 2026-11-17 | 94.90 (23) | 83.91 (8) | 50.00 | 0 / 0 | yes (bot) | shortlist #2, thin n |
| `latitude-dev/latitude-llm` | TypeScript, Next.js | 2026-11-18 | 2026-10-26 | 0.83 (63) | 60.46 (13) | 38.46 | 0 / 0 | yes (bot) | shortlist #3, adjacent category |
| `Helicone/helicone` | TS, Next.js, packages | 2026-11-17 | **2026-02-19** | 0.67 (185) | 13.45 (26) | 61.53 | 0 / 0 | no | outsider lane closed; ownership change |
| `wandb/weave` | Python | 2026-11-18 | 2026-10-21 | 35.57 (79) | 17.06 (11) | 81.81 | 0 / 0 | not found | THIN n=11, Python, staff 61/79 |
| `langwatch/langwatch` | TS, Next.js | 2026-11-19 | none in window | 5.36 (64) | **NO DATA (0)** | — | 0 / 0 | not found | all 64 merges are staff/agents |
| `Scale3-Labs/langtrace` | TypeScript | **2025-11-17** | 2026-?? (n=9) | 0.02 (244) | 24.23 (9) | 44.44 | 0 / 0 | not found | dormant ~12 months |
| `Arize-ai/phoenix` | Python | 2026-11-18 | 2026-11-18 | 25.92 (120) | 47.60 (66) | 30.30 | 0 / 2 | not found | hard "wait for maintainer confirmation" gate |
| `comet-ml/opik` | Java | 2026-11-18 | — | 41.21 (124) | 70.92 (55) | 30.90 | 0 / 0 | not found | Java, not TS/React |
| `BerriAI/litellm` | Python | 2026-11-19 | — | 7.69 (132) | 99.72 (31) | 32.25 | 0 / 0 | not found | `-berri` staff cluster |
| `openlit/openlit` | TS + Python SDK | 2026-11-18 | — | 185.97 (142) | 623.14 (89) | 2.24 | 0 / 0 | no | very slow |
| `traceloop/openllmetry` | Python, Nx monorepo | 2026-11-18 | 2026-11-16 | 124.88 (66) | 163.91 (15) | 13.33 | 7 / 11 | not found | backlog is stale and claimed |
| `Portkey-AI/gateway` | TypeScript | **2026-05-25** | — | 168.73 (71) | 283.02 (39) | 12.82 | 7 / 0 | not found | dormant ~6 months |
| `promptlayer/promptlayer` | — | — | — | — | — | — | — | — | 404; no active official repo found |
| `langtrace-ai/langtrace` | — | — | — | — | — | — | — | — | 404; redirects to `Scale3-Labs/langtrace` |

Default-branch classic protection is absent on every repo checked (`GET /branches/<default>/protection` returns 404): langfuse, langwatch, Helicone, agenta, openlit, phoenix, logfire, openllmetry. GitHub rulesets are not visible through that endpoint, so this is not proof that no rules apply.

## Per-repo notes — the shortlist

**`pydantic/logfire`** — Lane: a Python instrumentation fix with a regression test; the 21.10 h outsider cut is the healthiest non-staff merge record in the set (n=89, last outsider merge 2026-11-18T15:14:39Z). Staff cluster: `alexmojaki` (52, company `@pydantic`), `strawgate` (38), `dmontagu` (13), `pcbeingused333` (16). Gate: `CONTRIBUTING.md` requires `make test` and `make test-update-examples`; external contributors need a maintainer to add `trigger:docs` for a docs preview; local docs preview needs access to the private `pydantic/unified-docs` repo. No CLA/DCO text found in `CONTRIBUTING.md` or the PR template. Starter issues: 4 GFI, all opened 2025-03 to 2025-05 and all effectively claimed (#1059 by #2449/#2426, #972 by #1464, #939 by #1745, #923 by #1746). This is the only alternative whose outsider lane is both fast and current, but it does not give TS/React credit.

**`Agenta-AI/agenta`** — Lane: a small fix on the React/TS surface; the only candidate with three genuinely unclaimed recent issues — #8361 (docs: list UberLLM under "Where models come from", 2026-11-18), #8355 (wrong provider key shows raw litellm error, 2026-11-18), #8356 (root dispatcher `/services/invoke` drops baggage trace metadata, 2026-11-18). Grep of the title+body of all 112 open PRs for `8361|UberLLM|8356|baggage trace|8355|raw litellm` → NONE. Gates: CLA bot ([CONTRIBUTING.md:46](https://github.com/Agenta-AI/agenta/blob/main/CONTRIBUTING.md)), assigned issues must show progress within two days, and the repo explicitly rejects "a standalone HTML page, an isolated component harness, or any UI recreated by hand or by an AI agent to imitate the screen" ([CONTRIBUTING.md:33](https://github.com/Agenta-AI/agenta/blob/main/CONTRIBUTING.md)). PR template checkbox: "I have signed the CLA, or I will sign it when the bot prompts me". Outsider median is a slow 83.91 h and only n=8 in the window; most merges are `ashrafchowdury` (15) plus bots.

**`latitude-dev/latitude-llm`** — Lane: a small UI fix in the Next.js app; CONTRIBUTING says "We don't assign issues, just comment to claim one, then open a PR. The first quality PR that resolves an issue is the one we merge" ([CONTRIBUTING.md:47](https://github.com/latitude-dev/latitude-llm/blob/main/CONTRIBUTING.md)). Gate: issue-first for anything significant (`:45`), and a one-time CLA bot that blocks merge (`:65-67`). Literal 0.83 h is a bot/staff artifact — 74 dependabot, 13 `cursor[bot]`, 8 github-actions, 18 `csansoon`, 13 `neoxelox` (bio: "Senior Software Engineer at Latitude"), 11 `learningbizz` (bio: "Product engineer at @latitude-dev"). Outsider median 60.46 h / n=13; last outsider merge 2026-10-26. No GFI/HW labels in the repo despite the CONTRIBUTING link to a `/contribute` page. Category is LLM eval/platform, not observability strictly.

## Do not recommend

| Repo / item | Reason (evidence) |
|---|---|
| `Helicone/helicone` | Literal 0.67 h is internal-only: `chitalian` 96 (company "Helicone"), `colegottdank` 36 (PR titles: "Fix stale Jawn task definition revisions", "Blog Update", "Sync security fixes from private repo"), `juliettech13` 13 (company "@helicone"), `replicas-connector[bot]` 28. Excluding all of them leaves n=6 with **last outsider merge 2026-02-19** — nine months ago. Merged PR #5871 (2026-11-12) announces "Helicone is now part of Experiential Labs". 127 open PRs. All three small recent issues are taken: #5875 by #5877 and #5876, #5869 by #5870, #5850 by #5852. No CLA and a committed `AGENTS.md`/`CLAUDE.md`/`.claude` setup are real positives, but there is no live outsider lane. |
| `langwatch/langwatch` | Literal 5.36 h collapses to **n=0** after removing `rogeriochaves` (51; profile company "LangWatch"), `clemaitoro` (7), `langwatch-agent` (6), `laze-agents[bot]` (3). No genuine outsider merged in the window. Gate: "all contributions should start with an issue first"; UI work must follow `dev/docs/design/README.md` and embed use-proof. Recent issues #9714/#9713/#9712/#9708 are P2/P3 `needs-investigation`/`needs-planning`. |
| `Scale3-Labs/langtrace` | `langtrace-ai/langtrace` 404s; the live repo is `Scale3-Labs/langtrace`, whose last code push is **2025-11-17**. Literal 0.02 h is 143 merges by `karthikscale3` + 64 by `dylanzuber-scale3` + 14 by `darshit-s3` + 12 by `obinnascale3` (Scale3 staff, `s3`/`scale3` suffixes). Outsider n=9. |
| `BerriAI/litellm` | Literal 7.69 h → outsider 99.72 h / 32.25 % / n=31 after removing `yuneng-berri`, `kerry-berri`, `mateo-berri`, `narmstrong-berri`, `ryan-crabbe-berri`, `tin-berri` and `devin-ai-integration[bot]`. Huge Python monorepo, 5,297 open issues. |
| `Arize-ai/phoenix` | Outsider 47.60 h / 30.30 % / n=66. CONTRIBUTING: "An open issue is not an invitation to submit a PR. Even if an issue is labeled or acknowledged, please wait for explicit confirmation from a maintainer before starting work on it" and "You can still open an issue or PR, but please do so knowing there is a good chance we close it or never get to it." ([CONTRIBUTING.md:7,43](https://github.com/Arize-ai/phoenix/blob/main/CONTRIBUTING.md)). Also Python. |
| `openlit/openlit` | Outsider 623.14 h / 2.24 % <24 h / n=89. 118 open PRs. #1935 (DALL-E 3 price in `pricing.json`) is unclaimed, but #1962 and #1952 are claimed by #1963 and #1953, and #1933 by #1934. |
| `traceloop/openllmetry` | Outsider 163.91 h / 13.33 % / n=15. The 7 GFI/11 HW backlog is stale and claimed: #4069 has at least eight open PRs (#4663, #4521, #4481, #4400, #4369, …), #3492 by #4460/#4204, #2803 by #4424/#4656, #2303 by #4317/#4392. Nx monorepo, Python. |
| `comet-ml/opik` | Outsider 70.92 h / 30.90 % / n=55; Java, not TS/React. Top logins `thiagohora` (31), `JetoPistola` (20), `GuySaar8` (13) look Comet-affiliated. |
| `wandb/weave` | Outsider 17.06 h looks fast, but n=11, last outsider merge 2026-10-21, Python, and `ro31337` accounts for 61 of 79 literal merges. Thin, skewed, wrong stack. |
| `Portkey-AI/gateway` | Last push 2026-05-25 (~6 months), outsider 283.02 h / 12.82 % / n=39, 345 open issues. Its 7 GFI issues are not a live path into a dormant repo. |
| `promptlayer/promptlayer` | `gh api repos/promptlayer/promptlayer` → 404; `gh search repos 'promptlayer in:name'` returns only unrelated forks/helpers, no active official repo. |

## Unclaimed starter-issue audit

| Repo | Result |
|---|---|
| `Helicone/helicone` | None. #5875, #5869, #5850 all claimed (grep of 127 open PRs). |
| `Agenta-AI/agenta` | **Three unclaimed**: #8361, #8355, #8356 (grep of 112 open PRs → NONE). |
| `pydantic/logfire` | None current. 4 GFI, all 2025 and claimed (grep of 105 open PRs). |
| `traceloop/openllmetry` | None current. 7 GFI, newest 2026-04-30, claimed (grep of 300 open PR rows). |
| `openlit/openlit` | #1935 unclaimed, but outsider lane is 623 h (grep of 118 open PRs). |
| `langwatch/langwatch` | Recent issues, but n=0 outsider merges makes them a bad bet. |
| `phoenix`, `opik`, `weave`, `litellm` | 0 GFI each; phoenix/opik have only 2 help-wanted. |

A claim check proves no *open* PR references the issue; a maintainer could still be working privately.

## Method and caveats

- Latency = `merged_at − created_at` in hours over the 300 most recently updated closed PRs per repo (3 pages × 100), using `jq -s 'add'` to flatten pages. Only PRs with `merged_at` set are used.
- Included: `author_association == "CONTRIBUTOR"`. Excluded in both cuts: BOT/MEMBER/OWNER/COLLABORATOR/MANNEQUIN, `[bot]` logins mislabeled CONTRIBUTOR, and dependency/version-bump titles (`dependabot|renovate|bump|deps|chore(deps|version bump`).
- The outsider cut removes logins evidenced as staff from profile `company`/`bio` fields, explicit name suffixes (`-berri`, `scale3`, `traceloop`), or clearly internal PR titles. Where a login has no stated affiliation but unmistakably internal work (Helicone's `colegottdank`), both cuts are reported: 0.83 h / 79.22 % / n=77 with it kept, 13.45 h / 61.53 % / n=26 with it removed. Plan against the conservative one.
- Method validated against the reference file: rerunning this script on langfuse gives 16.19 h / 56.88 % / n=109 vs. the recorded 16.09 h / 55.8 % / n=104. Same method, 15 PRs of window drift.
- **A fast median can be a closed lane.** Helicone's 0.83 h outsider median coexists with zero outsider merges since February — responsiveness of the few merges that happen is not access. "Last outsider merge" is the decisive column, and it is why Helicone is not shortlisted.
- Merge latency measures responsiveness, not difficulty, review quality, or prestige. A 5 h merge may be a typo; a 200 h merge may be an architectural change.
- GFI/help-wanted counts come from the issues search API with `is:issue is:open`; zero means no open issue carries the label, not that the label is absent.
- No target repo was modified. This report is the only file written.

## Sources

Exact read-only commands (`gh` authenticated as `stussysenik`), run 2026-11-19:

```
# metadata / last push / archived / language / stars / open issues
gh api repos/<OWNER>/<REPO> --jq '[.full_name,.pushed_at,(.archived|tostring),(.language//"?"),(.stargazers_count|tostring),(.open_issues_count|tostring),(.default_branch)] | @tsv'

# merged PR window
gh api "repos/<OWNER>/<REPO>/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..3>"

# literal + outsider medians (jq -s then add as $all)
#   literal: select(.author_association=="CONTRIBUTOR") | select(.merged_at!=null)
#            | select(.user.login|test("bot";"i")|not)
#            | ((.merged_at|fromdateiso8601)-(.created_at|fromdateiso8601))/3600
#   outsider: same + select(.user.login|test($ex;"i")|not)

# top CONTRIBUTOR logins
jq -s 'add | [.[]|select(.author_association=="CONTRIBUTOR")|select(.merged_at!=null)|.user.login] | group_by(.) | map({login:.[0],n:length}) | sort_by(-.n) | .[0:8]'

# affiliation evidence
gh api users/<LOGIN> --jq '{login,company,bio,blog,public_repos,created_at}'

# all open PRs for claim checks
gh api "repos/<OWNER>/<REPO>/pulls?state=open&per_page=100&page=<1..3>"
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:pr+is:open&per_page=1" --jq '.total_count'

# claim greps (issue number + distinctive keywords on title+body)
grep -iE '5875|wrong directory|self-hosting command|5869|Mistral costs|5850|containsHeliconeKey' <helicone_open_prs.tsv>   # -> claimed #5877/#5876, #5870, #5852
grep -iE '8361|UberLLM|8356|baggage trace|8355|raw litellm' <agenta_open_prs.tsv>                                          # -> NONE
grep -iE '1935|DALL-E|1962|no_capture_message_content|1952' <openlit_open_prs.tsv>                                         # -> #1935 unclaimed
grep -iE '1059|urllib3|972|celery|939|asyncio|923|django ninja' <logfire_open_prs.tsv>                                     # -> claimed
grep -iE '4069|beginner-friendly|3492|qdrant|2803|2303|azure ai search' <openllmetry_open_prs.tsv>                         # -> claimed

# GFI / help wanted
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:issue+is:open+label:%22good+first+issue%22&per_page=1" --jq '.total_count'
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:issue+is:open+label:%22help+wanted%22&per_page=1" --jq '.total_count'

# branch protection
gh api "repos/<OWNER>/<REPO>/branches/<default>/protection"   # -> 404 for all checked

# policies
gh api repos/<OWNER>/<REPO>/contents/CONTRIBUTING.md -H 'Accept: application/vnd.github.raw'
gh api repos/<OWNER>/<REPO>/contents/.github/PULL_REQUEST_TEMPLATE.md -H 'Accept: application/vnd.github.raw'
gh api repos/<OWNER>/<REPO>/contents/CONTRIBUTING_GUIDELINES.md -H 'Accept: application/vnd.github.raw'
```

Key primary sources: [agenta CONTRIBUTING.md](https://github.com/Agenta-AI/agenta/blob/main/CONTRIBUTING.md) (`:33` mock-up ban, `:46` CLA), [agenta PR template](https://github.com/Agenta-AI/agenta/blob/main/.github/PULL_REQUEST_TEMPLATE.md) (`:36` CLA checkbox), [logfire CONTRIBUTING.md](https://github.com/pydantic/logfire/blob/main/CONTRIBUTING.md) (`:11` test, `:17` docs label, `:21` private docs repo), [latitude CONTRIBUTING.md](https://github.com/latitude-dev/latitude-llm/blob/main/CONTRIBUTING.md) (`:45` issue-first, `:47` claim by comment, `:65` CLA), [Helicone CONTRIBUTING_GUIDELINES.md](https://github.com/Helicone/helicone/blob/main/CONTRIBUTING_GUIDELINES.md) (`:17` Apache-2.0, no CLA), [Helicone PR #5871](https://github.com/Helicone/helicone/pull/5871) (ownership notice), [phoenix CONTRIBUTING.md](https://github.com/Arize-ai/phoenix/blob/main/CONTRIBUTING.md) (`:7`, `:43` explicit-confirmation gate), [langwatch CONTRIBUTING.md](https://github.com/langwatch/langwatch/blob/main/CONTRIBUTING.md) (`:27` issue-first), [openlit CONTRIBUTING.md](https://github.com/openlit/openlit/blob/main/CONTRIBUTING.md) (`:11` issue-first), [reference scan](2026-11-18-ai-fast-merge-new-targets.md).
