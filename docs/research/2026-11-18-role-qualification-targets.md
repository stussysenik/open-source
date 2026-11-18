# 2026-11-18 — Role-qualification OSS targets

Read-only research for five role families: Jane Street (OCaml/FP), Baseten (ML infra), Mercury (fintech), Notion (product/frontend), Perplexity Research Fellowship. Primary sources only. No clone, fork, commit, push, comment or PR on any target repo.

## Verdict

1 PASS — **Top 5, ranked by role signal × merge odds:** `basetenlabs/truss-examples` (3.5h clean median, direct ML-infra link), `makenotion/notion-sdk-js` (2.7h with the one confirmed staff login removed, official product/frontend SDK), `basetenlabs/truss` (31.5h strict clean median, the actual inference engine), `mercury/hs-temporal-sdk` (18.6h clean, direct Haskell/FP signal), Perplexity Research Fellowship (direct application path, not an OSS PR). Jane Street OSS is **not** a first-PR lane: `core` 36.6h with no merged PR since 2026-07-10; `bonsai` and `incremental` are stale.

2 PASS — **No target repo touches an already-evaluated repo.** `grep -rilE 'basetenlabs/truss|makenotion/notion-sdk-js|mercury/hs-temporal-sdk|janestreet/core' docs targets` → `NO PRIOR MENTION`. The one overlap is `ocaml/ocaml`, already measured in `docs/oss-mergeability-2026-11-17.md`; it is not re-recommended here.

3 PASS — **Three interpretation questions resolved:** Mercury is a fintech (`https://mercury.com/careers` → "Mercury is a fintech company, not an FDIC-insured bank"); its OSS org is Haskell-heavy (`https://github.com/mercury`), so the Haskell repos are a direct FP signal and only a *proxy* for its product/frontend roles. Notion's GitHub org is `makenotion` (`gh api orgs/makenotion --jq '.name'` → `Notion`; `gh api orgs/notion --jq '.name'` → `Trove`; `gh api orgs/notionhq --jq '.name'` → `Notion`, no SDK). The Perplexity Research Fellowship is real (`https://www.perplexity.ai/hub/research/fellowship` + Ashby portal).

4 FAIL — **No clean second Notion issue and no clean second Jane Street issue.** Both are marked NO DATA below rather than padded with blocked or stale issues. Baseten, Mercury and Notion AI/CLA policies are NO DATA from the docs checked.

---

## Cross-cutting table

Median hours = `created_at` → `merged_at` on recent merged community PRs, pages 1–3. `n` = genuine community PRs. Flags: SKEW (staff/bot-inflated), THIN (small sample), VOID (effectively closed), NO DATA (unverifiable).

| Target | Role link | Literal median | <24h | n | Clean median | Flag |
|---|---|---:|---:|---:|---:|---|
| `basetenlabs/truss-examples` | Baseten ML infra / FDE | 1.3h | 76.6% | 235 | 3.5h (n=108) | SKEW literal |
| `makenotion/notion-sdk-js` | Notion product/frontend | 1.2h | 79% | 105 | 2.7h (n=34) | SKEW literal, ksinder 71/105 |
| `basetenlabs/truss` | Baseten ML infra | 17.4h | 60% | 165 | 31.5h (n=62) | SKEW literal |
| `mercury/hs-temporal-sdk` | Mercury FP/infrastructure | 15.9h | 67.1% | 85 | 18.6h (n=35) | SKEW unresolved |
| Perplexity Research Fellowship | Research role, direct apply | — | — | — | — | Application, not OSS |
| `janestreet/core` | Jane Street OCaml | 36.6h | 42.9% | 14 | — | THIN, stale |
| `makenotion/notion-cookbook` | Notion product examples | 3.9h | 72.4% | 58 | 62h (n=6) | SKEW + THIN |
| `makenotion/notion-mcp-server` | Notion developer platform | 38.1h | 43.3% | 30 | — | SKEW (ksinder 10) |
| `mercury/nix-your-shell` | Mercury dev tooling | 88.6h | 20% | 20 | — | slow |
| `mercury/sentry-haskell` | Mercury FP | 2.7h | 100% | 2 | — | THIN + SKEW, both jun-mercury |
| `mercury/hs-opentelemetry` | Mercury FP | — | — | 0 | — | NO DATA |
| `basetenlabs/truss-go` | Baseten ML infra | — | — | 1 | — | THIN |
| `baseten/baseten-cli` | Baseten ML infra | 27.6h | 47.8% | 113 | — | — |
| `janestreet/base` | Jane Street OCaml | 438.5h | 25% | 36 | — | slow |
| `janestreet/bonsai` | Jane Street OCaml UI | 2040.4h | 0% | 2 | — | VOID + THIN, last 2023-07-19 |
| `janestreet/incremental` | Jane Street OCaml | 2373.9h | 33.3% | 3 | — | THIN + stale |

---

## Jane Street — OCaml / FP

**Role evidence.** `https://oxcaml.org/` — "OxCaml is a fast-moving set of extensions to the OCaml programming language… both Jane Street's production compiler, as well as a laboratory for experiments." Design goals: safe/convenient/predictable control over performance, fearless concurrency, layouts, allocation control. "OxCaml is open-source, and we're excited to welcome experimental users, especially researchers and tinkerers." Careers (`https://www.janestreet.com/join-jane-street/open-roles/`) via role pages: general SWE posts state FP/OCaml is not required but OCaml is the primary language; PL Engineer works on open-source OCaml/Python language implementations, type systems, compilers, runtimes and DSLs; Compiler Engineer works on the open-source OxCaml compiler (LLVM useful); Hardware uses OCaml and Hardcaml.

**Signal mapping.** OCaml/compiler work is the only direct signal. `ocaml/ocaml` was already evaluated at 146.9h / 25% / n=153 in `docs/oss-mergeability-2026-11-17.md`; do not re-measure it. Jane Street's own repos are slower and thinner.

**Repo facts.** `gh api repos/janestreet/core` → 1381 stars, 7 open issues, pushed `2026-11-03T18:14:19Z`, MIT. `gh api repos/janestreet/bonsai` → 1450 stars, pushed `2026-11-03T18:14:17Z`, MIT.

**Metrics** (`zsh merge_metrics.sh <repo>`, exact command in Method):

- `janestreet/core`: n=14, 36.6h, 42.9% <24h, last merged `2026-07-10T12:46:14Z`; rows_fetched=53. THIN + stale.
- `janestreet/base`: n=36, 438.5h, 25%, last 2026-05-15.
- `janestreet/bonsai`: n=2, 2040.4h, 0%, last 2023-07-19. VOID.
- `janestreet/incremental`: n=3, 2373.9h, 33.3%, last 2024-08-13. THIN + stale.

**Repo policy.** `gh api repos/janestreet/{core,bonsai,incremental}/contents/CONTRIBUTING.md` → "Contributions to this project are welcome and should be submitted via GitHub pull requests" and a required DCO sign-off (developercertificate.org text). Issue-first rule: NO DATA. AI policy: NO DATA.

**Recommended issues (≤2).**

- `janestreet/core#138` — "Feature Request: Allow setting the standard streams of Unix.create_process with optional arguments." Verified unclaimed: `gh api "repos/janestreet/core/pulls?state=open&per_page=100" --jq '.[] | select((.body // "") | test("#138\\b")) | "#\(.number) \(.title)"'` → no output. Small, self-contained API addition; the author already offered a PR, so coordinate before starting. Gate: **low merge odds** — open community PRs #182, #184 and #185 are still open against this repo.
- Second issue: **NO DATA** — do not pad. `core#183` is already occupied by open PR #184 "Handle minimum representable Time_ns spans."

**Verdict:** 1 PASS/FAIL — strong role signal, weak first-PR lane. If the goal is Jane Street qualification specifically, the durable artifact is OCaml/compiler work (OxCaml or upstream `ocaml/ocaml` per the prior evaluation), not a `bonsai` PR.

---

## Baseten — ML infrastructure

**Role evidence.** `https://www.baseten.co/careers/` — "We're an interdisciplinary team of researchers, engineers, and operators building the Inference Cloud… a hard systems problem that requires first-principles thinking across the entire stack." Open engineering roles include Forward Deployed Engineer, Software Engineer – Infrastructure, GPU Kernels, Training Infrastructure, Model Performance Systems, GPU Networking & Distributed Systems, Observability, Continuous Delivery, Testing Frameworks, plus Base Labs Research Scientist / Post-Training Applied Researcher and a Base Labs Fellowship. Product/design roles exist but are a minority. Cite: the careers page URL above.

**Signal mapping.** `truss` ("The simplest way to serve AI/ML models in production", `gh api repos/basetenlabs/truss`) is the closest OSS analogue to the inference-platform roles. `truss-examples` is the fastest entry lane; example/model work maps to FDE and deployment engineering, not to model research.

**Repo facts.** `gh api repos/basetenlabs/truss` → 1237 stars, 97 open issues, pushed `2026-11-18T00:31:54Z`, MIT. `gh api repos/basetenlabs/truss-examples` → 234 stars, 82 open issues, pushed `2026-11-17T17:23:02Z`, MIT.

**Metrics.**

- `truss-examples`: literal n=235, 1.3h, 76.6%, last `2026-11-17T16:30:55Z`. Top literal logins dsingal0 32, philipkiely-baseten 26, michaelfeil 22, htrivedi99 18, squidarth 16, FredLiu876 13 → SKEW. Excluding those six: n=108, 3.5h, 72.2%, 37 distinct logins, last 2026-11-17. **This is the cleanest lane in the whole set.**
- `truss`: literal n=165, 17.4h, 60%, last `2026-11-18T00:31:51Z`. Top logins michaelfeil 27, cretz 21, johnnt849 12, ndeepak-baseten 11, pat-baseten 7, iancarrasco-b10 6 → SKEW. Excluding those six plus `EXRE='(baseten|b10)$'`: n=62, 31.5h, 43.5%, 36 distinct logins.
- `baseten/baseten-cli`: n=113, 27.6h, 47.8%. `basetenlabs/truss-go`: n=1 → THIN.

**Repo policy.** `truss` CONTRIBUTING (via `gh api repos/basetenlabs/truss/contents/CONTRIBUTING.md`): "eagerly accepts contributions"; open an issue for bugs/features, PRs for changes, docs PRs welcome; tests with `uv run pytest truss/tests`; local dev on M1 not recommended, Codespaces/containers offered. `truss-examples` CONTRIBUTING: "Please open a PR to add a new model" into `model_library`; style guide, README layout, pin requirements. CLA: NO DATA. DCO: NO DATA. AI policy: NO DATA — no AI rule found in the checked CONTRIBUTING/README text; note that open PRs include `claude[bot]` and `factory-droid[bot]` activity, which is evidence of bot use, not of a stated policy.

**Recommended issues (≤2).**

- `basetenlabs/truss#2702` — "`LogWatcher._log_hashes` is a class-level set shared across instances." Body names `truss/cli/logs/base_watcher.py` and gives a no-network repro. Unclaimed: open-PR body grep for `#2702` → no output. Verdict: small, testable, in handwritten CLI code.
- `basetenlabs/truss-examples#425` — "`truss-transfer-cli: command not found`", with a linked `config.yaml` line. Unclaimed: open-PR body grep for `#425` → no output. Verdict: concrete config fix; acceptable first PR in the fastest lane. `#296` (Whisper Streaming timestamps) is unclaimed but needs more investigation.

**Do not recommend:** `truss#2747`, `#2725`, `#2709` — already have open PRs #2748, #2727, #2710 respectively.

**Verdict:** 1 PASS — best combination of direct role signal and demonstrated outsider merge throughput. Lead here.

---

## Mercury — fintech

**Company verification.** `https://mercury.com/careers` → careers at `/jobs`; "Mercury is a fintech company, not an FDIC-insured bank"; roles include Senior Frontend Engineer – Design Systems, Product/Backend/Full-Stack/Infrastructure, Investments, SRE, Treasury, Cards, AI Experiences; AI Guidelines at `/jobs/ai-usage-guidelines`. `https://github.com/mercury` → "Mercury open source projects", verified, linked to mercury.com, 9 repos, mostly Haskell: `hs-temporal-sdk`, `uniffi-bindgen-haskell`, `mercury-marketplace`, `fast-tags`, `sentry-haskell`, `hs-opentelemetry`, `hs-temporal-sdk-temp` (archived), `nix-your-shell`, `hspec`. `hs-temporal-sdk` README states it is "in production use at Mercury."

**Signal mapping.** The Haskell SDK repos are a direct FP/infrastructure signal and a *proxy only* for Mercury's fintech product/frontend roles. No React/web-stack OSS signal was found in this org. State that plainly in any application narrative.

**Repo facts.** `gh api repos/mercury/hs-temporal-sdk` → 75 stars, 42 open issues, pushed `2026-11-10T08:34:56Z`, BSD-3-Clause.

**Metrics.**

- `hs-temporal-sdk`: literal n=85, 15.9h, 67.1%, last `2026-11-09T14:36:35Z`. Top logins jkachmar 40, johnmastro 16, rgoomar 8, jkeuhlen 6, cullin-mercury 2 → SKEW. Excluding jkachmar/rgoomar/cullin-mercury: n=35, 18.6h, 68.6%, 12 distinct logins. johnmastro (16) and jkeuhlen (6) still look staff-adjacent; open PRs are dominated by jkachmar, iand675 and rgoomar. Treat the clean figure as optimistic.
- `sentry-haskell`: n=2, 2.7h, 100%, both jun-mercury → THIN + SKEW. Do not quote the 2.7h.
- `hs-opentelemetry`: rows_fetched=0 → NO DATA.
- `nix-your-shell`: n=20, 88.6h, 20%, last 2026-06-16.

**Repo policy.** `gh api repos/mercury/hs-temporal-sdk/contents/CONTRIBUTING.md` → 404; README exists. Issue-first rule: NO DATA. CLA: NO DATA. DCO: NO DATA. AI policy: NO DATA. Renovate bot is active on the repo (open PRs #405, #411, #395, etc.) — those are excluded from the metrics by the bump filter.

**Recommended issues (≤2).**

- `mercury/hs-temporal-sdk#288` — "`cabal repl doesn't work for core`", with a full Cabal-7125 error and a static/dynamic library diagnosis. Unclaimed: open-PR body grep for `#288` → no output. Verdict: self-contained dev-tooling fix with a reproducible error; good first Haskell PR here.
- `mercury/hs-temporal-sdk#356` — "Wire scheduleToStartTimeout and startToCloseTimeout for Nexus operations after sdk-core bump." Unclaimed: open-PR body grep for `#356` → no output. Verdict: real feature work but needs sdk-core knowledge; stretch, not first PR.

**Verdict:** 1 PASS with caveat — strongest FP signal after `ocaml/ocaml`, honest merge odds, but it does not evidence fintech web/product work. The Mercury careers page's AI Guidelines at `/jobs/ai-usage-guidelines` should be read before applying; its content is NO DATA in this research.

---

## Notion — product / frontend

**Slug verification (load-bearing).** `gh api orgs/makenotion --jq '{login,name,blog}'` → `makenotion`, `Notion`, `https://www.notion.so`. `gh api orgs/notion --jq '.name'` → `Trove`. `gh api orgs/notionhq --jq '.name'` → `Notion` but no SDK. `gh api repos/makenotion/notion-sdk-js` → "Official Notion JavaScript Client". `gh api repos/notionhq/notion-sdk-js` and `gh api repos/notion/notion-sdk-js` → 404. Other `makenotion` repos: `notion-mcp-server` (4714 stars), `notion-cookbook` (pushed `2026-11-18`), `notion-agents-sdk-js`.

**Role evidence.** `https://www.notion.so/careers` — "Notion is for people who care about craft and making work better for others." Open roles include Software Engineer, Early Career (AI); Software Engineer, Growth (Early Career); Software Engineer, Web Infrastructure; Software Engineer, Developer Platform; Software Engineer, Collections Experience; frontend/iOS/mobile internships. Values: "Customer in every room", "Own the outcome", "Why not today", "Direct and kind". In-person three days a week (Mon/Tue/Thu).

**Signal mapping.** `notion-sdk-js` is the official developer-facing product surface: strict TypeScript, public API types, compatibility guard. It is the best product/frontend signal in the set even though it is an SDK, not the Notion client UI.

**Repo facts.** `gh api repos/makenotion/notion-sdk-js` → 5690 stars, 59 open issues, pushed `2026-11-16T01:31:09Z`, MIT.

**Metrics.**

- Literal: n=105, 1.2h, 79%, last `2026-11-16T01:31:06Z`; community-only last `2026-11-05T18:46:27Z`. ksinder alone accounts for 71/105 → SKEW.
- Excluding ksinder: n=34, 2.7h, 64.7%, last 2026-11-02.
- Excluding ksinder, michaelfromyeg, elb-notion: n=28, 12.1h, 57.1%.
- Excluding six likely-staff logins (ksinder, michaelfromyeg, julyou, christinewa, elb-notion, hallie): n=21, 47.1h, 42.9%. The spread from 2.7h to 47.1h is the honest range; staff affiliation is not verifiable from REST alone.
- `notion-cookbook`: literal n=58, 3.9h, 72.4%; staff-heavy (jclem 19, neilsarkar 12, mjycho 9, emmaguo13 7). Staff-excluded n=6, 62h, 50% → SKEW + THIN.
- `notion-mcp-server`: n=30, 38.1h, 43.3%; ksinder 10 → SKEW.

**Repo policy.** `gh api repos/makenotion/notion-sdk-js/contents/CONTRIBUTING.md` → Node 24 / npm 11.10+, `npm ci`, add tests; "If it needs changes to generated endpoint files, ask a maintainer. The schema and generator are internal to Notion"; compatibility check via `npm run check:compatibility -- "$compat_dir/baseline/src/index.ts"`; `npm run check-links`; "record the checks you ran"; dependency updates wait until a release is at least 24 hours old. `gh api repos/makenotion/notion-sdk-js/contents/AGENTS.md` → generated files are `src/api-endpoints.ts`, `src/api-endpoints/`, `src/api-endpoint-methods.ts`, `build/`; handwritten files include `src/Client.ts`, `src/helpers.ts`, `src/errors.ts`, `src/webhooks.ts`, `src/type-utils.ts`; strict TypeScript, no `any`, braces on all control flow, no new dependencies. Issue-first rule: NO DATA. CLA: NO DATA. DCO: NO DATA. AI policy: NO DATA — no AI rule stated in either file checked.

**Recommended issues (≤2).**

- `makenotion/notion-sdk-js#444` — "`Buffer.from` isn't supported in all JavaScript runtimes." Body proposes `btoa` for OAuth basic auth. Verified live: `gh api repos/makenotion/notion-sdk-js/contents/src/Client.ts` still shows `Buffer.from(unencodedCredential).toString("base64")` at line 455; `#fetch` uses `globalThis`, and no `node-fetch` import remains. Open-PR body grep for `#444` → no output. Verdict: handwritten file, compat check ignores private implementation, small and testable. **Lead Notion issue.**
- Second issue: **NO DATA** — do not pad. Reason: most remaining type issues are in generated endpoint files and are maintainer-gated by `AGENTS.md#source-files`. Specifically `makenotion/notion-sdk-js#459` ("Remove dependency on node-fetch") is **stale** — `package.json` has no `node-fetch` and `Client.ts` uses `fetch.bind(globalThis)`; do not work it. `#472` is its duplicate. `#443` (relation `has_more`) and `#498` (cursor type) are likely generated and need maintainer approval first.

**Do not recommend:** `notion-sdk-js#654` — already has open PR #795. Any change under `src/api-endpoints*` without maintainer sign-off.

**Verdict:** 1 PASS with caveat — high role signal and historically fast merges, but the fast headline is heavily staff-skewed and the clean lane narrows sharply once staff logins are excluded. Land one handwritten `Client.ts` fix; do not assume the 1.2h applies to you.

---

## Perplexity Research Fellowship

**Existence and criteria (verified).** `https://www.perplexity.ai/hub/research/fellowship` — flagship early-career program, Predoctoral and Postdoctoral tracks, 3 months full-time, $180k / $220k annualized, rolling with priority deadline 2026-09-30 and open until filled, SF/Palo Alto/NYC, Nov 2026 and Jan 2027 cohorts, visa support. Research areas include multi-agent planning, continual learning, pre-training, human-AI interaction. Stated criteria: Analytical Thinkers, Experts Across Technical/Quantitative Disciplines, Technical Depth, Curiosity-Driven Researchers, Strong Communicators, Demonstrated Commitment — with the explicit line "you may be new to AI." Outputs: publications/research artifacts; possible conversion to a full-time research role.

**Application rule (load-bearing).** `https://jobs.ashbyhq.com/Perplexity/ab076e26-adf1-414f-a006-7b1bdc9247c8` — "You should write your application without assistance from other humans or AI models. Submitting writing from other humans or AI models as your own will result in permanent disqualification from employment at Perplexity." Also: "not an internship"; pre-graduation students need 1+ year approved leave. Board check: `curl -sL --max-time 25 "https://api.ashbyhq.com/posting-api/job-board/perplexity"` → 147 jobs, fellowship present.

**Signal mapping.** OSS PRs cannot substitute for this application. The qualifying artifacts are research outputs: a paper, a faithful reproduction with measured results, or a benchmark/eval with an honest write-up. Map the stated criteria directly — Technical Depth → reproduction of a paper in the listed areas; Curiosity-Driven → a self-posed experiment with a negative or null result reported; Strong Communicators → the write-up; "may be new to AI" → do not fabricate a research history.

**Recommended artifacts (≤2).**

- One faithful reproduction of a paper in multi-agent planning, continual learning, pre-training or human-AI interaction, with a written results section naming what failed to reproduce.
- One eval/benchmark contribution that makes an existing research result checkable, with the measurement protocol stated.

**Verification:** no open-PR check applies — this is an application path, not a repo. The application text must be written unaided, per the Ashby posting above.

**Verdict:** 1 PASS — a real, direct application route with a hard no-AI-writing rule. Treat OSS work as supporting evidence only; it does not satisfy the writing rule or the research-artifact criterion by itself.

---

## General rule for "similar roles"

1. Match the OSS stack to the actual JD, not to the company brand. Mercury's Haskell repos prove FP/infrastructure; they do not prove fintech product or frontend work. Notion's SDK proves TypeScript API craft; it does not prove client UI work.
2. Measure role signal and merge odds separately. A repo can be a perfect signal and a bad first PR (`janestreet/bonsai`: 2040.4h, n=2, last merge 2023-07-19). Rank by their product, not by either alone.
3. Read the repo's own policy before proposing work: generated-file boundaries (`makenotion/notion-sdk-js/AGENTS.md`), DCO (`janestreet/*/CONTRIBUTING.md`), issue-first (`basetenlabs/truss/CONTRIBUTING.md`). NO DATA is the answer when the doc is absent — not an inference from a similar repo.
4. Check the issue against open PRs before recommending it. Three of the freshest `truss` issues already have open PRs (#2747→#2748, #2725→#2727, #2709→#2710); `core#183` has PR #184; `notion-sdk-js#654` has PR #795.
5. Report the clean number beside the literal number whenever a login concentration is found. The literal figure is not false; it answers a different question about maintainer throughput.

---

## Do-not-recommend

- `janestreet/bonsai`, `janestreet/incremental` — VOID/THIN, last merges 2023-07-19 and 2024-08-13.
- `mercury/sentry-haskell` — both sampled PRs by jun-mercury; 2.7h is not an outsider number.
- `mercury/hs-opentelemetry` — NO DATA, 0 rows.
- `makenotion/notion-sdk-js#459` and `#472` — stale/duplicate; node-fetch already removed.
- `makenotion/notion-sdk-js#654` — occupied by PR #795.
- `basetenlabs/truss#2747`, `#2725`, `#2709` — occupied by PRs #2748, #2727, #2710.
- `basetenlabs/truss-go` — THIN, n=1.
- `ocaml/ocaml` — already evaluated in `docs/oss-mergeability-2026-11-17.md`; do not re-measure.
- Any generated endpoint change in `makenotion/notion-sdk-js` without maintainer sign-off.

---

## Overlap with prior evaluation

- `ocaml/ocaml`: 146.9h / 25% / n=153, recorded in `docs/oss-mergeability-2026-11-17.md`. Not re-recommended.
- `targets/shortlist.md`: no overlap — it covers onlook, fumadocs, openui, redux-devtools, open-design, penpot, opencode; none of this report's targets appear there.
- Verified mechanically: `grep -rilE 'basetenlabs/truss|makenotion/notion-sdk-js|mercury/hs-temporal-sdk|janestreet/core' docs targets` → `NO PRIOR MENTION`.
- Distinct from `docs/research/2026-11-17-*-raw.md` clusters: those cover FDE/systems/creative and vercel/ai; this report adds five new orgs.

---

## Method & caveats

**Metric command** (read-only, run as `stussysenik`; helper kept outside the campaign repo at `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/merge_metrics.sh`):

```sh
for p in 1 2 3; do
  gh api "repos/<repo>/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=$p" \
    --jq '.[] | {n:.number,assoc:.author_association,login:.user.login,utype:.user.type,created:.created_at,merged:.merged_at,title:.title}'
done
# then: keep merged != null, author_association == "CONTRIBUTOR", user.type != "Bot",
# drop logins matching (?i)(bot|\[bot\]|mannequin)$, drop titles matching
# (?i)(bump|dependabot|renovate|upgrade|version bump|release v),
# median of (merged-created)/3600, strict <24h.
```

**Staff-excluded command** (`merge_outsiders.sh <repo> <login> ...`, optionally `EXRE='(baseten|b10)$'`): same filter, plus explicit named-logins and regex exclusions.

**Issue verification command:**

```sh
gh api "repos/<repo>/pulls?state=open&per_page=100" \
  --jq '.[] | select((.body // "") | test("#<N>\\b")) | "#\(.number) \(.title)"'
```

Exact exclusions used: Notion `ksinder michaelfromyeg elb-notion` (and the six-login variant shown above); Baseten truss `michaelfeil cretz johnnt849 ndeepak-baseten pat-baseten iancarrasco-b10` plus `EXRE='(baseten|b10)$'`; truss-examples `dsingal0 philipkiely-baseten michaelfeil htrivedi99 squidarth FredLiu876`; Mercury `jkachmar rgoomar cullin-mercury`.

- Window is `state=closed&sort=updated&direction=desc`, pages 1–3: recently-*updated* closed PRs, not strictly recently created. `rows_fetched` is reported where it is small (`janestreet/core` 53, `mercury/hs-opentelemetry` 0).
- `author_association == CONTRIBUTOR` is coarse: it includes embedded and contracted developers. Staff exclusion is by login name, which is judgement, not verified affiliation. Where affiliation cannot be proven, the range is reported.
- Latency measures maintainer throughput, not time-to-first-review, not review quality, and not the odds that a *new* contributor's PR merges. A fast median can be batch merges; a slow one can be selective review.
- No success claim rests on a doc that was not read: AI policy, CLA, DCO and issue-first rules are marked NO DATA wherever the relevant repo doc was absent or silent.
- No target repo was cloned, forked, committed to, pushed to, commented on or PR'd. All facts are from public REST data, the official careers pages, and in-repo policy files fetched read-only.
- House method and flag definitions: `docs/oss-mergeability-2026-11-17.md` (Method & caveats).

---

## Sources

**Company / role (primary):**
- `https://oxcaml.org/`
- `https://www.janestreet.com/join-jane-street/open-roles/` and role pages reached from it
- `https://www.baseten.co/careers/`
- `https://mercury.com/careers` → `https://mercury.com/jobs`, `https://mercury.com/jobs/ai-usage-guidelines`, `https://github.com/mercury`
- `https://www.notion.so/careers`
- `https://www.perplexity.ai/hub/research/fellowship`
- `https://jobs.ashbyhq.com/Perplexity/ab076e26-adf1-414f-a006-7b1bdc9247c8`
- `curl -sL --max-time 25 "https://api.ashbyhq.com/posting-api/job-board/perplexity"`

**Repo facts and policy (exact commands):**
- `gh api orgs/{notion,notionhq,makenotion} --jq '{login,name,blog}'`
- `gh api repos/{notionhq/notion-sdk-js,notion/notion-sdk-js}`
- `gh api repos/makenotion/notion-sdk-js/contents/{CONTRIBUTING.md,AGENTS.md,package.json,src/Client.ts}`
- `gh api repos/basetenlabs/truss/contents/CONTRIBUTING.md`; `gh api repos/basetenlabs/truss-examples/contents/CONTRIBUTING.md`
- `gh api repos/janestreet/{core,bonsai,incremental}/contents/CONTRIBUTING.md`
- `gh api repos/mercury/hs-temporal-sdk/contents/CONTRIBUTING.md` → 404
- `gh api repos/<repo> --jq '[.full_name,.stargazers_count,.open_issues_count,.pushed_at,(.license.spdx_id//"none")]|@tsv'`
- Issue and open-PR commands in Method above.

**Prior campaign context:** `docs/oss-mergeability-2026-11-17.md`, `targets/shortlist.md`, `docs/structure.md`.
