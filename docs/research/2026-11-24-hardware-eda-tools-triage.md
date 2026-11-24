# Embedded / firmware / EDA — high-merge-probability issue triage (2026-11-24)

READ-ONLY triage with `gh` CLI / `gh api`, authed as `stussysenik` (`gh auth status`: `repo`, `read:org`, `workflow`). No clone, fork, push, PR, issue comment, or review reply. Sources: authenticated GitHub REST only; no web search. Protocol: `docs/oss-playbook.md` §2, `docs/process.md` § "Pre-contribution conventions gate", `ULTIMATE.md` §18 (past is the spec). Owner resolution was the first step: `antmicro/renode` is a fork of `renode/renode`, and `electrosmith/DaisySP` returns 404 — the live owner is `daisyaudio/DaisySP`.

## Verdict

Two candidates survive in one repo. **Pick: `The-OpenROAD-Project/OpenROAD#12405`** — `map_combinationals` replaces a constant-0 node with `TIEHI`, the reporter offers the PR and both tests, and a second comment confirms the wrong netlist in a real CoralNPU block. **Runner-up: `The-OpenROAD-Project/OpenROAD#12341`** — a shift-by-width bug with a full diagnosis and an exhaustive check, but it is a question with an area cost (+0.2 % cells, +0.09 % area) that needs a maintainer direction first.

The other five repos fail hard gates: Yosys explicitly bans LLM-generated PRs, Klipper's tracker is abandoned, and Prusa, renode and DaisySP have no community merges in the window. OpenROAD is the only GO.

## Repo activity

Window 2026-09-25 → 2026-11-24. Counts from the 100 most recently updated closed PRs per repo (`gh api repos/<owner>/<repo>/pulls?state=closed&per_page=100&sort=updated&direction=desc`, filter `merged_at >= "2026-09-25"`). "Community" = `author_association` of `CONTRIBUTOR` or `FIRST_TIME_CONTRIBUTOR`, login not matching `bot`; this excludes insiders and bots. Push dates and open-issue counts from `gh api repos/<owner>/<repo>` (GitHub's `open_issues_count` includes open PRs).

| Repo | Pushed | Open issues (API) | Merged in window | Community | Last community merge | Last merge overall | Verdict |
|---|---|---|---|---|---|---|---|
| `The-OpenROAD-Project/OpenROAD` | 2026-11-24 | 293 | 83 | 39 (47 %) | 2026-11-24 #12398 `jhkim-pii` | 2026-11-24 #12230 | **GO — primary target** |
| `YosysHQ/yosys` | 2026-11-24 | 597 | 81 | 31 (38 %) | 2026-11-24 #6522 `MegaLoliSlayer` | 2026-11-24 #6522 | NO-GO — LLM ban |
| `Klipper3d/klipper` | 2026-11-20 | 264 | 21 | 16 (76 %) | 2026-11-10 #7429 `MRX8024` | 2026-11-10 #7429 | NO-GO — tracker unused |
| `prusa3d/Prusa-Firmware-Buddy` | 2026-11-16 | 475 | 0 | 0 | — | 2025-08-14 #4757 | NO-GO — dormant |
| `renode/renode` | 2026-11-24 | 470 | 0 | 0 | — | 2026-08-12 #924 | NO-GO — dormant |
| `daisyaudio/DaisySP` | 2026-09-28 | 31 | 1 | 0 | — | 2026-09-28 #166 | NO-GO — dormant |

OpenROAD's community cadence is real and repeatable: 39 merges in the window, including #12398 on the triage date, and other examples #12428 (`xia-chao`) and #12208 (`LucasYuki`). Yosys has comparable cadence but a binding policy gate. Klipper's 16 community merges are not reachable through its issue tracker: issue #6804 says "This GitHub issue tracker is no longer used. To report an issue see [Contact](https://www.klipper3d.org/Contact.html)."

## Ranked shortlist

### 1. `The-OpenROAD-Project/OpenROAD#12405` — `map_combinationals` maps a constant-0 node to `TIEHI`

- **State**: open, created 2026-11-20, updated 2026-11-21, **1 comment**, labels `bug, syn`, assignee `maliberty`, no cross-referenced PR (`gh api repos/The-OpenROAD-Project/OpenROAD/issues/12405`; timeline xrefs `[]`; open-PR title scan clean).
- **Failure**: `y = (a & b) & (a & ~b)` is 0 for every input, but the reported netlist drives `y` from `TIEHI`. `syn::map_combinationals_cmd` on a node constant over a cut with no inputs yields a tie-high. Repro is IR text from `src/syn/test/cm_test.cc`, no hardware.
- **Why it merges**: the reporter localizes it to `combinational_mapper.cc` (`Mapping::prepareMatches` drops out-of-support cut variables), `combinational_mapper_npn.cc` (both 0-input early returns leave the output complement at default), and `target_index.cc` (`buildIndex` registers both tie cells under one key), and supplies the fix and the test: a `kCmTestCases` case plus a direct two-helper check at 0 inputs. Verbatim offer: "Happy to open a PR with the change and both tests if that direction is right."
- **Real-design weight**: commenter `shivarammysore` (2026-11-21) reports three constant-0 nodes emitted as `TIEHI` in a full CoralNPU/ASAP7 `synthesize`, each feeding register inputs — a functional difference, not an IR-only corner case.
- **Feasibility on Mac**: repro is text-only (`syn::parse`, `syn::map_combinationals_cmd`, `syn::dump`). `docs/user/Build.md` gives a Homebrew macOS path with no `sudo` and a `bazelisk run --//:platform=cli //:install` CLI build; workflow `github-actions-macos-bazel.yml` builds on `macos-latest`. Merge requirements are DCO sign-off (`git commit -s`), tests, clang-format and green CI.
- **Test target**: `cm_test` (`openroad/syn/test/BUILD:124`, `cm_test.cc`).
- URL: https://github.com/The-OpenROAD-Project/OpenROAD/issues/12405

### 2. `The-OpenROAD-Project/OpenROAD#12341` — shift by an amount at or past the width in `bitblast`

- **State**: open, created/updated 2026-11-18, **0 comments**, labels `bug, question, syn`, assignee `povik`, no cross-referenced PR (`gh api repos/The-OpenROAD-Project/OpenROAD/issues/12341`; timeline xrefs `[]`; open-PR title scan clean).
- **Failure**: with 4-bit `a` and 4-bit `b`, `a << 8` returns `a` instead of `0`; the emitted netlist never reads `b[3]`. Cause: `openroad/syn/src/flow/bitblast.cc` lines 463, 490, 517, 546 — the `if (shift >= n)` tests `break` at the first overflowing amount bit, so higher bits are never read.
- **Why it merges**: the issue includes a minimal Nangate45 repro, an exhaustive check across widths up to 4, strides 1–3 and 3-bit amounts, and a named fix (OR that bit with all higher amount bits before applying the fill). Reporter offer: "If you would like a PR, we would add a `bitblast_test.cc` case … and run the `syn` tests."
- **Risk**: the `question` label is load-bearing — the reporter asks "Is this intended?" and the change is measured at +2,164 cells (+0.2 %) and +142 um² (+0.09 %) on CoralNPU with no proven wrong result at those sites. Needs a maintainer direction comment before the PR.
- **Test target**: `bitblast_test` (`openroad/syn/test/BUILD:163`, `bitblast_test.cc`).
- URL: https://github.com/The-OpenROAD-Project/OpenROAD/issues/12341

## Pick and runner-up

**Pick — #12405.** Highest merge probability per unit of effort in the field: active repo with 39 community merges since 09-25, a functional wrong-netlist bug, a fix already described to the function and line, a reporter who offers the PR and tests, and a second comment that removes the "corner case" objection. First move is a short direction comment, then the `kCmTestCases` case plus the 0-input NPN helper check.

**Runner-up — #12341.** Stronger raw diagnosis and a clean exhaustive check, but gated on a design answer and an accepted area regression. Take it if a maintainer confirms the frontend does not narrow the amount; otherwise #12405 needs no such negotiation.

## Go / no-go

- **OpenROAD — GO.** Only repo with both cadence and an unclaimed, diagnosed issue. No LLM prohibition found in the contributing text or PR template read; DCO, tests, clang-format and CI apply.
- **Yosys — NO-GO.** `docs/source/yosys_internals/extending_yosys/contributing.rst`: "Please do not file pull requests to our GitHub projects containing LLM generated code." A hard policy gate regardless of its 31 community merges.
- **Klipper — NO-GO.** Issue tracker explicitly unused (#6804); real reports go to `klipper3d.org/Contact.html`, so there is no GitHub issue to convert into a PR. CONTRIBUTING also requires high-impact, prior-tested changes with real printer evidence.
- **Prusa / renode / DaisySP — NO-GO.** 0 / 0 / 0 community merges in the window; last merges 2025-08-14 #4757, 2026-08-12 #924, 2026-09-28 #166. Dormancy fails the cadence gate.
- **Overall — GO, one target only.** Both shortlisted issues are in OpenROAD; do not split effort across the five rejected repos.

## Explicit rejects

OpenROAD:
- **#11982** — "Fixes #11982" already in open PR #12076.
- **#11460** — claimed by `saadafsy` in comments; cross-reference #11716.
- **#12160** — cross-reference #12284 and contested in-thread.
- **#12095** — open PR #12105; not reproducible on Apple arm64 because x86_64 and arm64 use signed `char` differently.
- **#12185** — assigned `dsengupta0628`, who has active cluster_flops PRs #12394 and #12395.

Yosys: rejected at repo level by the LLM-generated-code ban.

Klipper: rejected at repo level by the abandoned tracker (#6804).

Prusa, renode, DaisySP: rejected at repo level by dormancy (0 community merges each in the window).

## Evidence / gaps

- All claims come from `gh api` reads on 2026-11-24; commands below. No state was mutated.
- GitHub's `open_issues_count` includes PRs; an issue-only search for OpenROAD returned 144 open issues. The table uses the API count for all six repos so the comparison is uniform.
- Collision checking used full open-PR lists plus `/issues/<n>/timeline` cross-references and issue bodies/comments for claim language. The Search API rejected the cross-PR queries, so a private or freshly opened duplicate could be missed. Both shortlisted issues have empty xref arrays and no keyword title in the open-PR scan.
- OpenROAD assigns issues through `.github/workflows/gemini-triage.yml` ("Assignee candidates are best effort"), so `povik` / `maliberty` assignment is triage routing, not proof of a human claim.
- Neither candidate was reproduced locally (read-only mandate; no clone/build). #12405's repro is text-only; #12341's fix is measured on the reporter's port, not on a patched checkout of this repo.
- Merge counts are a 100-PR sample sorted by update time; for these repos the window reaches back past 2026-09-25, but it is a sample, not full history. Prusa/renode/DaisySP counts are small enough that percentages would be noisy, so percentages are omitted for them.

## Evidence commands

```bash
# identity
gh auth status

# owner resolution
gh api repos/antmicro/renode --jq '.parent.full_name'
gh api repos/electrosmith/DaisySP            # 404
gh api repos/daisyaudio/DaisySP
gh api repos/YosysHQ/yosys
gh api repos/Klipper3d/klipper
gh api repos/prusa3d/Prusa-Firmware-Buddy

# metadata
for repo in YosysHQ/yosys The-OpenROAD-Project/OpenROAD Klipper3d/klipper \
            prusa3d/Prusa-Firmware-Buddy renode/renode daisyaudio/DaisySP; do
  gh api "repos/$repo" --jq '[.full_name,.pushed_at[0:10],(.open_issues_count|tostring)] | @tsv'
done

# activity / cadence per repo
for repo in YosysHQ/yosys The-OpenROAD-Project/OpenROAD Klipper3d/klipper \
            prusa3d/Prusa-Firmware-Buddy renode/renode daisyaudio/DaisySP; do
  printf '%s\t' "$repo"
  gh api "repos/$repo/pulls?state=closed&per_page=100&sort=updated&direction=desc" \
    --jq '([.[] | select(.merged_at != null and .merged_at >= "2026-09-25")]) as $m
          | ($m | map(select((.author_association == "CONTRIBUTOR" or
                             .author_association == "FIRST_TIME_CONTRIBUTOR") and
                            (.user.login | test("bot";"i") | not)))) as $c
          | [($m|length|tostring), ($c|length|tostring),
             ($c | sort_by(.merged_at) | last |
              [.merged_at[0:10], (.number|tostring), .user.login] | join("/"))] | @tsv'
done

# candidates, comments, collisions
gh api repos/The-OpenROAD-Project/OpenROAD/issues/12405
gh api repos/The-OpenROAD-Project/OpenROAD/issues/12405/comments
gh api "repos/The-OpenROAD-Project/OpenROAD/issues/12405/timeline?per_page=100" \
  --jq '[.[] | select(.event=="cross-referenced") | .source.issue.number]'
gh api repos/The-OpenROAD-Project/OpenROAD/issues/12341
gh api repos/The-OpenROAD-Project/OpenROAD/issues/12341/comments
gh api "repos/The-OpenROAD-Project/OpenROAD/issues/12341/timeline?per_page=100" \
  --jq '[.[] | select(.event=="cross-referenced") | .source.issue.number]'
gh api "repos/The-OpenROAD-Project/OpenROAD/pulls?state=open&per_page=100&sort=updated&direction=desc" \
  --jq '.[] | [.number,.title] | @tsv' | grep -iE 'bitblast|tiehi|map_combinationals'

# rejected candidates
gh api repos/The-OpenROAD-Project/OpenROAD/issues/11982
gh api repos/The-OpenROAD-Project/OpenROAD/issues/11460
gh api repos/The-OpenROAD-Project/OpenROAD/issues/12160
gh api repos/The-OpenROAD-Project/OpenROAD/issues/12095
gh api repos/The-OpenROAD-Project/OpenROAD/issues/12185
gh api repos/Klipper3d/klipper/issues/6804

# policy and macOS feasibility
gh api repos/YosysHQ/yosys/contents/docs/source/yosys_internals/extending_yosys/contributing.rst \
  -H 'Accept: application/vnd.github.raw'
gh api repos/The-OpenROAD-Project/OpenROAD/contents/CONTRIBUTING.md \
  -H 'Accept: application/vnd.github.raw'
gh api repos/The-OpenROAD-Project/OpenROAD/contents/docs/user/Build.md \
  -H 'Accept: application/vnd.github.raw'
gh api repos/The-OpenROAD-Project/OpenROAD/contents/.github/workflows/github-actions-macos-bazel.yml \
  -H 'Accept: application/vnd.github.raw'
gh api repos/The-OpenROAD-Project/OpenROAD/contents/.github/workflows/gemini-triage.yml \
  -H 'Accept: application/vnd.github.raw'

# test targets
gh api repos/The-OpenROAD-Project/OpenROAD/contents/openroad/syn/test/BUILD \
  -H 'Accept: application/vnd.github.raw' | grep -nE 'cc_test|name =|srcs'
```
