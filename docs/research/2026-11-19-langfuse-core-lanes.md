# 2026-11-19 — Langfuse core-product contribution lanes

**Verdict: 0 viable lanes.** Every open issue in `langfuse/langfuse` and
`langfuse/langfuse-python` that carries a clear maintainer blessing is either
claimed by an open PR, explicitly reserved internally, or has been reversed by
a later maintainer comment. No unclaimed, blessed, core-product issue with a
≤ half-day scope survives the audit.

Strongest near-miss: `langfuse/langfuse#20371` — blocked by open PR #20392,
opened three hours after the blessing.

---

## 1. Scope and method

- Evidence sources, only: `gh issue list/view`, `gh api .../comments`,
  `gh api .../timeline`, `gh pr list/view`, `gh repo view`, `gh api` for
  CI/contents/labels/trees, and `gh search issues|prs`. No memory, no secondary
  write-ups, no clones, no commits. [C1]
- Repos verified:
  - `langfuse/langfuse` — TypeScript, 37,605 stars, pushed
    `2026-11-19T00:47:18Z`. [C1]
  - `langfuse/langfuse-python` — Python, 516 stars, pushed
    `2026-11-16T04:56:32Z`. [C1]
- Search surface: monorepo `open_issues_count=1178`, python
  `open_issues_count=162`. [C2]
- Claim audit definition: an issue is DEAD if its timeline has a
  `cross-referenced` PR that is `state=open`, or a `gh search prs --state open`
  hit matching the issue's specific fix. A later maintainer reversal or an
  explicit "we won't accept" also kills it. [C3][C4][C5]

---

## 2. Label-level blessing inventory — all empty except claimed pairs

| Signal | Repo | Open issues |
|---|---|---|
| `ready-for-agent` | langfuse | #17626, #19478 — both claimed [C6] |
| `community-contribution` | both | 0 [C7] |
| `good first issue` | both | 0 [C7] |
| `help wanted` | both | 0 [C7] |
| `oss-pr` | both | 0 [C7] |
| `needs-grilling` | langfuse | #19410, #18912, #16630, #16501 — no maintainer blessing comment [C6][C8] |

`ready-for-agent` is the strongest available blessing label; both instances were
applied by human maintainer `marksalpeter` and both are dead:

- #19478 "Project sentinel redirects to a stale scheme on the same hostname"
  → open PR #19479 "fix(web): keep same-host project sentinel redirects on the
  current origin" (`state=open`, created `2026-10-30T05:34:07Z`). [C6][C9]
- #17626 "Prisma adapter crashes on SSO login when IdP returns non-standard
  tokens" → open PR #17634 "fix: strip unknown OAuth token fields in linkAccount
  to prevent Prisma crash" (`state=open`, created `2026-09-18T09:30:27Z`). [C6][C9]

---

## 3. Candidate ledger

### 3.1 Explicit maintainer blessing — all disqualified

**#20371 — bug: CLICKHOUSE_MIGRATION_SSL always sets skip_verify=true, migrations never verify the ClickHouse certificate**
- Repo: `langfuse/langfuse`; `state=open`; created `2026-11-17T14:37:07Z`;
  updated `2026-11-17T17:01:24Z`; 1 comment; labels `bug, self-hosting,
  [Core] ClickHouse database`. [C10]
- Blessing: `[Steffen911 | MEMBER | 2026-11-17T17:01:14Z] "We'd be happy to
  accept a contribution on this. I think having a dedicated
  CLICKHOUSE_MIGRATION_SSL_SKIP_VERIFY with a default set to true makes a lot
  of sense."` [C11]
- Claim audit: timeline cross-references open PR
  `langfuse/langfuse#20392` "fix(clickhouse): let migrations verify the server
  certificate via CLICKHOUSE_MIGRATION_SSL_SKIP_VERIFY", author `tomwangcn`,
  created `2026-11-17T20:00:07Z`, body "Fixes #20371". [C12][C13]
- Why core: `[Core] ClickHouse database` label; migrations are load-bearing for
  every self-hosted deployment. Scope ≤ half-day: three shell scripts plus env
  wiring. Likely files: `packages/shared/clickhouse/scripts/up.sh`, `down.sh`,
  `drop.sh`, with `packages/shared/clickhouse/migrations/README.md` as the
  contract. [C14]
- Verdict: **DEAD — claimed** (PR opened ~3 h after the blessing).

**#8197 — bug: Okta authentication fails when Langfuse is behind a reverse proxy due to Secure Cookie handling**
- Repo: `langfuse/langfuse`; `state=open`; created `2025-07-30T04:03:34Z`;
  updated `2026-08-12T15:52:42Z`; 10 comments; labels `bug, feat-auth,
  self-hosting`. [C10]
- Blessing: `[Steffen911 | MEMBER | 2025-07-30T09:25:33Z] "If you're ready to
  open a pull request, we would highly appreciate it. Feel free to tag me here
  or in the PR once it's ready."` [C15]
- Reversal: `[Steffen911 | MEMBER | 2025-10-17T09:45:41Z] "In this case it's
  more likely to be on the next-auth side and there is little we can do without
  an upstream patch. I'll keep this open, but I don't expect a patch from the
  Langfuse side."` [C15]
- Claim audit: zero cross-referenced PRs in timeline; zero hits in
  `gh search prs --state open` for "okta secure cookie", "reverse proxy secure
  cookie", "Okta authentication proxy". [C12][C16]
- Why core: `feat-auth` + `self-hosting`; SSO behind TLS-terminating proxies.
  Scope/fix: a reporter posted a config-only workaround (`NEXTAUTH_COOKIE_SECURE`,
  `NEXTAUTH_TRUST_HOST`, `NEXTAUTH_COOKIE_DOMAIN`, `AUTH_OKTA_CHECKS`), so the
  remaining work is documentation, not a code seam. [C15]
- Verdict: **DEAD — blessing superseded by maintainer**.

**#16185 — feat(redis): support Microsoft Entra ID authentication**
- Repo: `langfuse/langfuse`; `state=open`; created `2026-08-16T19:04:23Z`;
  updated `2026-11-12T10:39:12Z`; 8 comments; labels `self-hosting, feature,
  infra`. [C10]
- Blessing: `[Steffen911 | MEMBER | 2026-08-18T09:08:17Z] "Does it make sense
  if you copy the state from #14650 and address the open topics? If you then
  open a new pull request to replace 14650 we can probably get it merged
  quickly."` [C17]
- Claim audit: reporter `Karan9bhat` replied "yes, sure. i can start work on
  this and raise a new PR" then "PR #16444 is open for review". PR #16444
  `state=open`, created `2026-08-22T19:04:29Z`. [C17][C13]
- Why core: Redis auth for self-hosted infra; scope medium, not clearly
  half-day. Verdict: **DEAD — claimed + scope too large**.

**#1214 — feat(langchain): extract value as string form prompttemplates**
- Repo: `langfuse/langfuse`; `state=open`; created `2024-02-20T14:06:34Z`;
  updated `2026-11-13T20:01:54Z`; 3 comments; labels include `stale, prio-low`. [C10]
- Blessing: `[marcklingen | MEMBER | 2024-02-23T18:43:28Z] "Open for
  contributions on this!"` [C18]
- Claim audit: open PR `langfuse/langfuse-js#871` "fix(langchain): normalize
  prompt template outputs". [C12]
- Verdict: **DEAD — claimed, 2+ years stale, non-core SDK/integration**.

**#906 — feat(python-sdk): Introduce custom error types instead of bare exception**
- Repo: `langfuse/langfuse`; `state=open`; created `2024-01-17T20:26:46Z`;
  updated `2026-11-13T20:01:41Z`; 4 comments; labels `stale, prio-low,
  prio-medium, sdk-python`. [C10]
- Blessing: `[marcklingen | MEMBER | 2024-02-12T14:03:30Z] "We put it on our
  backlog to address but are also very open to contributions on this."` [C18]
- Claim audit: open PRs #17505 and #17980 both "introduce custom error types
  for eval runner". [C12]
- Verdict: **DEAD — claimed twice, stale**.

**#597 — feat(openai-python): native support for assistants**
- Repo: `langfuse/langfuse`; `state=open`; created `2023-11-29T11:23:29Z`;
  updated `2026-11-13T20:01:40Z`; 7 comments; labels `prio-medium, sdk-python,
  integration-openai`. [C10]
- Blessing: `[marcklingen | MEMBER | 2024-01-04T18:53:34Z] "Happy to support
  on a PR on this with feedback as we'd be keen to extend support to
  assistants."` [C19]
- Claim audit: multiple volunteers (`Dev-Khant`, `agemcipe` with progress
  reported); PR `langfuse/langfuse-python#297` closed. No clean unclaimed seam. [C12][C19]
- Verdict: **DEAD — claimed, 3 years old, integration not core**.

**langfuse-python#1667 — Suppress "Placeholders have not been resolved" warning when MessagesPlaceholder use is intentional**
- Repo: `langfuse/langfuse-python`; `state=open`; created `2026-05-22T01:55:16Z`;
  updated `2026-08-12T13:31:21Z`; 1 comment; labels `bug, sdk-python,
  integration-langchain, integrations`. [C10]
- Blessing: `[hassiebp | COLLABORATOR | 2026-06-15T08:45:02Z] "Thanks for
  raising this - happy to review a PR 👍"` [C18]
- Claim audit: open PR `langfuse/langfuse-python#1689` "fix(langchain):
  silence intentional placeholder warnings", author `fengjikui`, created
  `2026-06-07T16:32:07Z`. [C12][C13]
- Verdict: **DEAD — claimed**.

### 3.2 Maintainer-commented issues with weak or no directional blessing

| Issue | Repo | Metadata | Maintainer signal | Verdict |
|---|---|---|---|---|
| #12422 | langfuse | open, created 2026-03-06, 5 comments, `bug, stale` [C10] | no contribution direction; open PR `langfuse-python#2117` [C12] | DEAD — claimed |
| #11104 | langfuse | open, created 2025-12-12, 7 comments, `bug, stale` [C10] | open PR `langfuse-python#1473` [C12] | DEAD — claimed |
| #10592 | langfuse | open, created 2025-11-20, 17 comments, `bug` [C10] | open PR #19483 "fix(otel): normalize Strands cache tokens…" [C12] | DEAD — claimed |
| #13724 | langfuse | open, created 2026-05-19, 4 comments, `bug, feat-llm-cost-tracking` [C10] | fix belongs upstream in `langchain-ai/langchain-aws` [C12] | DEAD — upstream |
| #17582 | langfuse | open [C10] | `hassiebp` called it a connection issue; no "wanted" direction [C20] | DEAD — weak signal |
| #18002 | langfuse | open [C10] | `Steffen911` only asked "Did the suggestions here help?"; no xref [C20] | DEAD — weak signal |
| #12785 | langfuse | open [C10] | clarification + workaround only [C18] | DEAD — no blessing |
| #8020 | langfuse | open [C10] | explanation of ADK span data only [C18] | DEAD — no blessing |
| #8063 | langfuse | open [C10] | maintainer asked for repro ID twice [C18] | DEAD — needs repro |
| #7995 | langfuse | open [C10] | `maxdeichmann`: "We will check what we can do about this … may take some time as we have more pressing priorities" [C18] | DEAD — internal |
| #10716 | langfuse | open [C10] | `marliessophie`: "I will take this away and see if we can add a patch" [C18] | DEAD — internal |

### 3.3 Explicit rejections / reservations

| Issue | Maintainer quote | Verdict |
|---|---|---|
| #14897 | `[marliessophie \| MEMBER \| 2026-10-06] "Thanks for offering to contribute! We won't be accepting a PR for experiment deletion"` [C18] | DEAD — rejected |
| #12738 | `[bezbac \| MEMBER \| 2026-07-14] "we're not planning to accept a large community contribution for this work at the moment"` [C18] | DEAD — rejected |
| #3315 | `[Steffen911 \| MEMBER \| 2025-09-23] "we won't accept PRs for this issue at the time"` [C18] | DEAD — rejected |
| #18592 | `[wochinge \| CONTRIBUTOR \| 2026-10-14] "this is a fairly big feature which needs careful design. We'll handle this internally hence."` [C20] | DEAD — internal |
| #16520 | `[Steffen911 \| MEMBER \| 2026-08-25] "We'll look into rollups … from within the maintainer group … Your suggested implementation will unfortunately break at scale."` [C20] | DEAD — internal + open PR #16682 |
| #16077 | `maxdeichmann` says trace-level metrics were removed as "extremely inefficient"; pre-aggregation is roadmap, no timeline [C20] | DEAD — roadmap |
| #18057 | `[hassiebp] "This is already fixed on main"` [C20] | DEAD — fixed |

---

## 4. Ranked top 3 — none viable

1. **#20371 — ClickHouse migration SSL verification.** Why this one: only
   issue with an explicit "happy to accept a contribution" plus a concrete
   design decision from a MEMBER, and a half-day file list. **Blocker:** PR
   #20392 opened 2026-11-17T20:00:07Z, "Fixes #20371". [C11][C12][C13]
2. **#8197 — Okta / Secure cookie behind reverse proxy.** Why this one:
   explicit "we would highly appreciate" PR invitation, no competing PR.
   **Blocker:** the same maintainer later said there is "little we can do
   without an upstream patch" and "I don't expect a patch from the Langfuse
   side"; remaining work is a config workaround, not code. [C15][C12][C16]
3. **#16185 — Redis Microsoft Entra ID auth.** Why this one: maintainer gave
   an exact merge path ("copy the state from #14650 … get it merged quickly").
   **Blocker:** reporter claimed it and opened PR #16444; scope also exceeds
   half a day. [C17][C13]

**Recommendation:** do not open a PR against any of these. New blessed lanes
must be waited for; `ready-for-agent` is the only label that reliably marks
them, and new instances should be claim-audited within hours of appearing.

---

## 5. Merge latency estimate (context only)

Recent merged community PRs in `langfuse/langfuse`, created→merged on
2026-11-18: #20447 16:29→16:41 (~12 min), #20442 13:57→14:14 (~17 min),
#20437 13:43→14:14 (~31 min), #20431 12:43→13:07 (~24 min), #20425
10:39→11:25 (~46 min). Non-team authors `LysanderKie`, `nkabardin`,
`tobi12345`. [C21]

So latency is not the constraint: a well-scoped community fix can merge the
same day. The constraint is lane availability — every blessed lane is already
taken or withdrawn.

---

## 6. Command citations

- [C1] `gh repo view langfuse/langfuse --json nameWithOwner,primaryLanguage,stargazerCount,pushedAt` and same for `langfuse/langfuse-python`.
- [C2] `gh api repos/langfuse/langfuse --jq '.open_issues_count'`; `gh api repos/langfuse/langfuse-python --jq '.open_issues_count'`.
- [C3] `gh api repos/langfuse/langfuse/issues/<N>/timeline --paginate --jq '.[] | select(.event=="cross-referenced") | "\(.source.issue.html_url) | \(.source.issue.state) | \(.source.issue.title)"'`.
- [C4] `gh search prs --repo langfuse/langfuse --state open -- "<keywords>" --json number,title`.
- [C5] `gh api repos/<repo>/pulls/<N> --jq '{state,merged_at,title,created_at}'`.
- [C6] `gh search issues --repo langfuse/langfuse --state open --label "ready-for-agent" --json number,title`; plus `gh api repos/langfuse/langfuse/issues/19478/timeline --paginate` and `.../17626/timeline --paginate`.
- [C7] `gh search issues --repo <repo> --state open --label "community-contribution"` / `"good first issue"` / `"help wanted"` / `"oss-pr"` for both repos.
- [C8] `gh api repos/langfuse/langfuse/issues/<N>/comments --paginate --jq '.[] | select(.author_association=="MEMBER" or .author_association=="OWNER" or .author_association=="COLLABORATOR") | ...'` for N in 19410, 18912, 16630, 16501.
- [C9] `gh api repos/langfuse/langfuse/pulls/19479 --jq ...`; `gh api repos/langfuse/langfuse/pulls/17634 --jq ...`.
- [C10] `gh api repos/<repo>/issues/<N> --jq '"\(.state) | \(.created_at) | \(.updated_at) | \(.comments) | \(([.labels[].name]|join(","))) | \(.title)"'`.
- [C11] `gh api repos/langfuse/langfuse/issues/20371/comments --paginate --jq '.[] | "[\(.user.login) | \(.author_association) | \(.created_at)] \(.body)"'`.
- [C12] `gh api repos/<repo>/issues/<N>/timeline --paginate --jq '.[] | select(.event=="cross-referenced") | "\(.source.issue.html_url) | \(.source.issue.state) | \(.source.issue.title)"'` for each issue listed.
- [C13] `gh api repos/<repo>/pulls/<N> --jq '"state=\(.state) | author=\(.user.login) | created=\(.created_at) | merged=\(.merged_at) | title=\(.title)"'` for N in 20392, 16444, 1689, 2117, 1473, 19483, 16682, 19479, 17634.
- [C14] `gh api "repos/langfuse/langfuse/git/trees/main?recursive=1" --jq '.tree[].path' | grep -E '\.sh$' | grep -i -E 'clickhouse|migrat'`; `gh api repos/langfuse/langfuse/contents/packages/shared/clickhouse/migrations`.
- [C15] `gh api repos/langfuse/langfuse/issues/8197/comments --paginate --jq '.[] | "[\(.user.login) | \(.author_association) | \(.created_at)] \(.body)"'`.
- [C16] `gh search prs --repo langfuse/langfuse --state open -- "okta secure cookie"`; `"reverse proxy secure cookie"`; `"Okta authentication proxy"` — all returned zero.
- [C17] `gh api repos/langfuse/langfuse/issues/16185/comments --paginate --jq '.[] | "[\(.user.login) | \(.author_association) | \(.created_at)] \(.body)"'`.
- [C18] Maintainer-comment sweep: candidate set from `gh search issues --repo <repo> --state open --commenter=<maintainer>` for maintainers `hassiebp, marcklingen, maxdeichmann, Steffen911, marksalpeter, tyr1k, wochinge, niklassemmler, roytong, nimarb, bezbac, marliessophie, jannikmaierhoefer`; then `gh api repos/<repo>/issues/<N>/comments --paginate --jq '.[] | select(.author_association=="MEMBER" or .author_association=="OWNER" or .author_association=="COLLABORATOR") | select(.body | test("happy to|accept|contribution|welcome|pick up|go ahead|feel free|open a PR|open a pull|we.d love|up for grabs|if anyone|great idea|good idea|please (open|do|add)|spec|go for it|please (help|fix|implement)|we can (fix|add|do)"; "i")) | ...'`. 158 unique candidate issues, 29 matching maintainer comments.
- [C19] `gh api repos/langfuse/langfuse/issues/597/comments --paginate --jq ...`.
- [C20] Comments fetched for #17582, #18002, #18592, #16520, #16077, #18057 via the same `gh api repos/langfuse/langfuse/issues/<N>/comments --paginate` pattern.
- [C21] `gh pr list --repo langfuse/langfuse --state merged --limit 60 --json number,author,createdAt,mergedAt,title`.

---

## 7. Negative-result checks

- No clone, no commit, no push, no CI run. Only this file was written. [C1]
- Already-dead lanes from the prior triage were not re-reported as live:
  #20340 (fixed), #1799 (disproved), #20456 (open-PR blocked), and all logfire
  lanes. [C1]
- `gh api repos/langfuse/langfuse/collaborators` → HTTP 403 "Must have push
  access to view repository collaborators." Maintainer associations were
  therefore taken from `author_association` on comments, not from that endpoint.
