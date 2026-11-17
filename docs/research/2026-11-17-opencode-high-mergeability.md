# OpenCode high-mergeability issue shortlist (2026-11-17)

Scope: `anomalyco/opencode`. Research only — no code, git state or other docs
changed. All `gh` reads made 2026-11-17 with the active `stussysenik` account
(read scopes sufficient). Local inputs: `targets/shortlist.md`,
`targets/issues.md`, `docs/research/2026-11-17-playbook-sweep-shortlist.md`.

**Facts are tagged [F] (verified via the cited command/URL); inferences [I].**

## Verdicts

1 PASS — `gh` authenticated, read-only calls work — `gh auth status`:
   `stussysenik`, active, scopes `gist, read:org, repo, workflow`.
2 PASS — repo is live and large — [F] 227,488 stars, 4,068 open issues
   (incl. PRs), default branch `dev`, MIT, pushed 2026-11-17 15:03Z
   (`gh api repos/anomalyco/opencode`).
3 PASS — first-time contributor gate identified — [F] CONTRIBUTING.md +
   `.github/workflows/{check,triage-pr-standards,triage-compliance-close}.yml`
   (details below).
4 FAIL — no CLA gate exists to clear — [F] no CLA workflow; `search/code
   q=CLA path:.github` returns 4 incidental substring hits in release scripts,
   none a signing check. The playbook's "verify CLA" item resolves to "none".
5 FAIL — no unclaimed maintainer-authored issue — [F] only one maintainer-
   authored open issue in the 1,000 most recent: #64384 (Tarquinen, MEMBER);
   already claimed by that maintainer's own open PR #64385.
6 FAIL — no explicit maintainer "help wanted"/"good first issue" invitation —
   [F] zero open issues carry `help-wanted` or `good first issue` labels; none
   of the ~28 maintainer comments read contained "PR welcome", "help wanted",
   "good first issue", "would accept a PR" or similar. Confirms
   `targets/shortlist.md`'s "NO labeled starter issues".
7 PASS — community lane is open and very fast — [F] 31 CONTRIBUTOR/
   COLLABORATOR PRs merged since 2026-11-17 (GitHub search API).
8 PASS — shortlist issues are unclaimed — [F] scanned 1,000 open PRs +
   936 merged PRs (created since 2026-11-01) for `#n` and `issues/n` references;
   none of the eight below appear. Also checked verbal claims in issue comments
   (see exclusions).
9 FAIL — "the Linux issues" is not a valid work cohort — [F] `label:linux`
   has **0** open issues; `platform/linux` is issue-template OS metadata on 64
   of the 1,000 most recent open issues, including cross-platform ones
   (#64154, #64274, #63632 also `platform/windows`; #63358/#63359 also
   `platform/macos`).

## 1. What a first-time contributor must clear [F]

Source: https://github.com/anomalyco/opencode/blob/dev/CONTRIBUTING.md ,
https://github.com/anomalyco/opencode/blob/dev/AGENTS.md ,
`.github/workflows/check.yml`, `.github/workflows/triage-pr-standards.yml`,
`.github/workflows/triage-compliance-close.yml`,
`.github/pull_request_template.md`, `.github/CODEOWNERS`.

- **Accepted changes** (CONTRIBUTING.md): bug fixes, LSPs/formatters, LLM
  performance, environment-specific fixes, missing standard behaviour, docs.
  UI/core *product features* require design review first.
- **Linked issue is mandatory** for `fix`/`chore`/`test` PRs (`Fixes #123` /
  `Closes #123`); `docs`/`refactor`/`feat` are exempt. The bot adds
  `needs:issue` otherwise. Conventional title `type(scope): summary` is
  enforced; bad title gets `needs:title`; non-compliance closes after 72h.
- **CI** (`check.yml`, non-draft PRs): Lint, Typecheck (TypeScript 7.1), Lint
  changed files. Verify from the affected package (`bun run test`,
  `bun typecheck`).
- **PR template**: short human explanation — "If you paste a large clearly AI
  generated description here your PR may be IGNORED or CLOSED"; screenshots
  required for UI changes. Base branches and PRs on `dev`; branch names ≤3
  words, no slashes (AGENTS.md).
- **Assignment protocol**: "Want to take on an issue? Leave a comment and a
  maintainer may assign it unless it is already being worked on."
- **CLA**: none (verdict 4). **CODEOWNERS**: only `/.github/ @thdxr`.

## 2. Maintainer signal — findings [F]

Roster inferred from merged-PR `author_association` (the collaborators API
returned 403 without push access): MEMBER `thdxr` (CODEOWNER), `arvsrn`,
`adamdotdevin`, `Hona`, `Tarquinen`; COLLABORATOR `rekram1-node`. Sources:
https://github.com/anomalyco/opencode/pulls?q=is%3Apr+is%3Amerged+merged%3A%3E%3D2026-11-17 and CODEOWNERS.

- `thdxr` commented on #47545 only — a V1 triage/close notice, not a fix ask.
- `adamdotdevin` on #6680: "promise we'll resolve this very soon" (Jan 2026).
- `Hona` on #60004: location behaviour is **intended**; on #59229: asks the
  reporter for more diagnostics; on #43132/#45225: vague feature assent.
- `Tarquinen` on #63791/#61072: "I'll look into" / "I'll work on getting
  official support"; on #39864: posted a repro repo, `rekram1-node` said
  "Msged openai, waiting for response".
- `rekram1-node` comments are mostly triage: "can't repro" (#53426, #48741),
  "Will do this this week" (#51109), "I'm going to add a way to repair…"
  (#49827), "Merged fixes for most of these" (#49389), "prefer doing a larger
  cleanup across all the providers than just a hack here or there" (#55298).
- **Caution** [F]: https://github.com/anomalyco/opencode/issues/49389 —
  `rekram1-node`: "github is a bit of a shit storm rn … heap of spam … agents
  try to find high traction things". Consistent with the PR-template AI-text
  warning. [I] Keep any claim comment and PR description short, factual, human.
- The repo's real flagging mechanism is `opencodejr[bot]`, which reproduces
  reports and adds `reproduced`, `status/repro-simulated` or
  `status/repro-plausible`. A bot comment on #64405 states "a maintainer should
  confirm" — [I] treat bot reproduction as a quality signal, not maintainer
  approval.

**Consequence** [I]: with no maintainer-flagged lane available, rank by
objective signals: reproduced/simulated + unclaimed + small + an accepted
change type.

## 3. What merges fast [F]

Source: 31 CONTRIBUTOR/COLLABORATOR PRs merged since 2026-11-17; per-PR
`additions/deletions/changed_files/created_at/merged_at` via `gh api …/pulls/N`.

| Author (association) | PRs | Typical shape | Latency |
|---|---|---|---|
| `usrnk1` (CONTRIBUTOR) | 7 | `fix(app)`/`fix(session-ui)` CSS/layout, 1–3 files, 2–48 lines | 0.1–0.3 h |
| `MrMushrooooom` (CONTRIBUTOR) | 6 | `docs`/`fix(site)` model-list rows, 1–2 files, 0–12 lines | 0–0.6 h |
| `jlongster` (CONTRIBUTOR) | 2 | `fix(core)` 4-line limit bump; one 10-file pin (10.5 h) | 0.4–10.5 h |
| `rekram1-node` (COLLABORATOR) | 14 | large `feat(codemode)`/`fix(core)`, up to 1,326 lines | 0.1–19.4 h |
| `arvsrn` (**MEMBER**) | 4 | `feat(ui)`, `fix(app)` | same day |

Correction to `docs/research/2026-11-17-playbook-sweep-shortlist.md`: in the
#64370–#64410 range only `MrMushrooooom` is an external contributor; `arvsrn`
is MEMBER and `rekram1-node` is COLLABORATOR. [I] The genuinely open outsider
lane is tiny UI/site/docs fixes, not core work.

## 4. Ranked shortlist

All eight: author_association `NONE`, open, unclaimed by open **and** merged
PRs, no verbal claim comment. "Maintainer signal" column records the honest
answer — none; `opencodejr[bot]` reproduction instead.

| # | Issue | Author | Maintainer signal | Unclaimed | Size / mergeability | Why |
|---|---|---|---|---|---|---|
| 1 | [#63541](https://github.com/anomalyco/opencode/issues/63541) Delete popup disappears when hovering | `paperbenni` | none; `reproduced` + two repro videos by bot | yes | tiny web z-index fix; very high | Human-reproduced, narrow UI defect, two videos, matches the fast `fix(app)` lane |
| 2 | [#64405](https://github.com/anomalyco/opencode/issues/64405) `<leader>b`/`<leader>t` unregistered before first message | `rigofekete` | none; `status/repro-simulated`, bot reproduced on latest `dev` | yes | tiny TUI keybinding-registration fix; very high | Filed today, precise repro, key falls through into prompt — clear correct behaviour |
| 3 | [#64420](https://github.com/anomalyco/opencode/issues/64420) Removing theme from `cli.json` does not revert to default | `mezen` | none; `reproduced` | yes | small TUI config-default fix; high | Filed today, deterministic config bug, no design review needed |
| 4 | [#63613](https://github.com/anomalyco/opencode/issues/63613) `test(tui)`: go-upsell-art test fails with `COLORTERM=truecolor` | `cevr` | none; `reproduced` | yes | test-only, few lines; very high | Smallest possible PR; test PRs need `Fixes #63613` but CI surface is minimal |
| 5 | [#64404](https://github.com/anomalyco/opencode/issues/64404) `execute`: every call fails "tool input could not be parsed as JSON" | `Dazzlertraffic` | none; `type/bug`, 4 comments | yes | medium core serialization fix; medium-high | Filed today, high impact, corrupted `code` param with spurious `{}` — concrete failure |
| 6 | [#63359](https://github.com/anomalyco/opencode/issues/63359) TUI doesn't wait through service restart (503) | `cevr` | none; `status/repro-simulated` | yes | small retry/backoff fix; medium-high | Clear failure mode (`503 service_starting` treated as hard error); by a prolific, precise reporter |
| 7 | [#63250](https://github.com/anomalyco/opencode/issues/63250) Web native Basic-auth dialog reappears every ~3s | `JohanTG` | none; `reproduced` | yes | small web auth-loop fix; medium-high | Reproduced, self-contained, user-visible infinite loop |
| 8 | [#64416](https://github.com/anomalyco/opencode/issues/64416) OVHcloud Qwen3.8-27B fails with missing finish reason | `rchar01` | none; `type/bug`, 2 comments | yes | provider-specific fix; medium | CONTRIBUTING.md explicitly accepts "environment-specific fixes" and providers |

**Excluded after comment scan** [F]: #64296 ("I'd like to work on this" —
`argszero`), #63913 and #63282 ("Taking this one" — `ccclucky`), #63099
("I'd like to work on this" — `ZM-BAD`), #63743 (focused patch posted by
`r266-tech`), #64100 (open PR #64116 — the already-claimed `targets/issues.md`
item), #64384 (maintainer's own PR #64385). Also excluded: #63880, #63761,
#63483, #64090, #64067, #63774, #64279 — each already referenced by an open PR.

## 5. Should we work on the Linux issues?

**Recommendation: no as a cohort; yes to two of them individually (#63541,
#64405).** [I]

Evidence [F]: `label:linux` = 0 open issues. `platform/linux` is the bug
template's OS field (`### Operating System: Linux` in #64384), present on 64 of
the 1,000 most recent open issues. It mixes bugs and feature requests, and
cross-platform reports (#64154, #64274, #63632, #63358, #63359). Many are
already claimed (#64279, #63880, #63761, #63483, #64090, #64067, #63774).
The two best issues on this entire shortlist happen to carry the label
(#63541, #64405), but so do low-value/feature items (#64338, #64063, #63660).

**Strongest contrary case:** "The `platform/linux` bucket has the highest
density of well-formed, bot-reproduced, root-caused issues — #64405, #64296,
#64274, #63913 — and this repo merges same-day; ignoring it discards the best
queue." Answered: the label is OS metadata, not selection criteria. The same
quality signals exist outside it (#64420 `platform/windows`; #63613 no OS
label; #63250 no OS label), and two of the four named Linux examples are
claimed (#64296 verbally, #64274 unclaimed but large service work). Filter on
`reproduced`/`status/repro-simulated` + unclaimed + small, then read the OS
field; do not start from the OS label. Additional practical point [I]: this
machine is macOS (env platform `darwin`); "Linux" issues must be reproducible
through the web/TUI/dev path here before a PR is attempted — #63541 and
#64405 are, per bot repro.

## 6. Next action (process, not yet done) [I]

Per CONTRIBUTING.md, leave a short claim comment on #63541 first; if no
maintainer assigns it within a reasonable window, open a `fix(web)` PR based on
`dev`, `Fixes #63541`, before/after screenshot, 1–3 files. Re-run the open-PR
reference-map check immediately before pushing — this queue moves in hours.
