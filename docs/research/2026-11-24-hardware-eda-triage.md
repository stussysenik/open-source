# Hardware / EDA OSS — high-merge-probability issue triage (2026-11-24)

READ-ONLY triage with `gh` CLI / `gh api`, authed as `stussysenik`. No clone, fork, push, PR, issue comment, or review reply; no state mutated. Sources: authenticated GitHub REST only, no web search. Protocol: `docs/oss-playbook.md` §2 (external-repo gate), `docs/process.md` § "Pre-contribution conventions gate", `ULTIMATE.md` §18 (past is the spec). Owner resolution was the first step: several requested names were wrong or dead — `mutable-instruments/modules` is 404, the real Eurorack owner is `pichenettes/eurorack`, KiCad libraries archived in 2021 and moved to GitLab, `glasgow` resolves to `GlasgowEmbedded/glasgow`, and GSG repos are lowercase `greatscottgadgets/<repo>`.

## Verdict

**Pick: `GlasgowEmbedded/glasgow#1285` — `applet.memory.25q quirks for Puya`.** Unclaimed, labels `applet, memory-25q`, and the maintainer whitequark named the exact fix in-thread: update `SFDPCollection.erase_sizes` by JEDEC ID inside `CommandSet.apply_quirks`. Reproducible from an SFDP dump with no hardware; Python-only test path. Glasgow is the only repo here with a live community-merge cadence (23 community merges since 2026-09-25, latest 2026-11-24).

**Runner-up: `greatscottgadgets/hackrf#1824` — `hackrf_get_clikin_status() can corrupt clock generator registers`.** Real firmware race, unclaimed, zero comments, labels `bug`. Weaker on merge probability (1 community merge in the window) and hard hardware-bound: needs a HackRF Pro and arm-none-eabi to validate.

**Overall: GO only for 100% human-written code. NO-GO for AI-assisted contributions.** Both viable repos explicitly ban LLM-generated code — Glasgow in `docs/manual/src/contribute.rst`, and hackrf by maintainer mossmann on #1822 (2026-10-15): "We do not accept LLM-generated contributions." This is a hard gate, not a style preference; an AI-assisted PR here is a rejection that costs the maintainer review time (§18).

## Repo activity

Window 2026-09-25 → 2026-11-24. Counts from the 100 most recently updated closed PRs per repo (`gh api repos/<owner>/<repo>/pulls?state=closed&per_page=100&sort=updated&direction=desc`, filter `merged_at >= "2026-09-25"`); "community" excludes maintainer/bot author logins. Last-merge dates from the same response sorted by `merged_at`.

| Repo | Merged in window | Community merges | Last community merge | Last merge overall | Verdict |
|---|---|---|---|---|---|
| `GlasgowEmbedded/glasgow` | 56 | 23 (41%) | 2026-11-24 #1350 | 2026-11-24 | **Primary target** |
| `greatscottgadgets/hackrf` | 3 | 1 (33%) | 2026-10-07 #1821 | 2026-10-07 | Conditional, hardware-bound |
| `greatscottgadgets/greatfet` | 0 | 0 | — | 2026-08-21 | NO-GO — dormant |
| `pichenettes/eurorack` | 0 | 0 | — | 2023-03-03 | NO-GO — dormant |
| `KiCad/kicad-symbols`, `-footprints`, `-packages3D` | — | — | — | archived 2021 | NO-GO — archived, moved to GitLab |
| `mutable-instruments/modules` | — | — | — | — | Does not exist (404) |

Glasgow's community merges are recent and repeatable — 56 merged PRs and 23 community in the window, with #1350 landing on the triage date. Hackrf's single community merge (#1821, 2026-10-07) predates the candidate issues; the repo is slow, not dead. Greatfet and Eurorack are dormant by last-merge date and fail the cadence gate outright.

## Ranked shortlist

### 1. `GlasgowEmbedded/glasgow#1285` — applet.memory.25q quirks for Puya

- **State**: open, created 2026-09-13, updated 2026-10-05, **2 comments**, labels `applet, memory-25q`, no assignee, no linked PR (`gh api repos/GlasgowEmbedded/glasgow/issues/1285`; open-PR scan shows no `apply_quirks` / Puya PR).
- **Ask**: add erase-size quirks for Puya P25Q flash chips. Maintainer whitequark, verbatim: "Could you send a PR updating `glasgow.arch.qspi.nor.CommandSet.apply_quirks`? All it needs is to update the `SFDPCollection.erase_sizes` dictionary based on JEDEC IDs." Follow-up: "In #1312 I've added `SFDPCollection.parse_bytes` to make doing that less miserable."
- **Why it merges**: the maintainer named the function, the data structure, and the source of truth (JEDEC IDs), so there is no design decision left. #1312 already shipped `SFDPCollection.parse_bytes` at `software/glasgow/protocol/sfdp.py:593` to make the change small; the target fix is `software/glasgow/arch/qspi/nor.py:440`. Datasheet/SFDP literacy is the whole skill signal — a hardware-engineering credit, not a code-golf exercise.
- **Feasibility on Mac**: no hardware and no FPGA toolchain needed. CI is Python-only (`pdm run test` → `python -m unittest`); builds use YoWASP (WebAssembly), so no vendor toolchain install. A supplied SFDP dump plus a unit case over `parse_bytes` is enough for a truthful repro.
- URL: https://github.com/GlasgowEmbedded/glasgow/issues/1285

### 2. `greatscottgadgets/hackrf#1824` — `hackrf_get_clkin_status() can corrupt clock generator registers`

- **State**: open, created/updated 2026-10-15, **0 comments**, label `bug`, no assignee, no linked PR (`gh api repos/greatscottgadgets/hackrf/issues/1824`; open-PR scan clean). Cross-references closed #1822.
- **Failure**: a concurrency/race in the clock-status read path can corrupt clock-generator registers. Fix lives in the firmware ISR/I2C path — `firmware/hackrf_usb/usb_api_register.c` and `firmware/common/i2c_lpc.c`.
- **Why it is real**: it is a genuine firmware bug with a specific mechanism, not a feature request or a docs nit. Zero maintainer disagreement on disk.
- **Risk**: hardware-bound — needs a HackRF Pro to reproduce the clock corruption plus the arm-none-eabi toolchain to build firmware. Only 1 community merge in the window, and the repo's most recent interaction with a similar report (#1822) was an explicit LLM contributions ban. Validation cost is much higher than the pick.
- URL: https://github.com/greatscottgadgets/hackrf/issues/1824

## Pick and runner-up

**Pick — Glasgow #1285.** Best ratio of merge probability to effort across the field: the only candidate whose fix shape was dictated by the maintainer, in a repo with a same-week community merge cadence. First move is the narrow PR whitequark asked for — `erase_sizes` keyed by JEDEC ID in `apply_quirks`, using `parse_bytes` from #1312 — with a unit case built from a public SFDP dump. No hardware, no vendor toolchain, no design negotiation.

**Runner-up — hackrf #1824.** Stronger raw engineering content, weaker delivery: a hardware race in firmware with no available fixture here. Take it only if a HackRF Pro and arm-none-eabi are on hand. The LLM ban applies equally; this repo's maintainer stated it on-record.

## Explicit rejects

Glasgow:
- **#1354** — assigned to `ld-cd`.
- **#1302** — maintainer revD1 checklist, covered by PR #1315.
- **#1276 / #1229** — maintainer-owned.
- **#1261** — docs-only; no hardware credit.
- **#765** — stale ESD part swap; no current maintainer signal.
- **#984** — already fixed by commit `b6e401e8`; not open work.

Hackrf:
- **#1799** — covered by open PR #1800.
- **#1822** — closed and explicitly rejected as LLM-assisted (2026-10-15, mossmann); the reject is on-record, do not re-litigate.
- **#1828** — assigned to maintainer `mossmann`.

Repos dropped by owner/activity gate:
- `greatscottgadgets/greatfet` — no merges since 2026-08-21; dormant.
- `pichenettes/eurorack` — no merges since 2023-03-03; dormant.
- `KiCad/kicad-symbols`, `kicad-footprints`, `kicad-packages3D` — archived 2021, project moved to GitLab; no GitHub contribution path.
- `mutable-instruments/modules` — 404; does not exist under that owner/name.

## Evidence / gaps

- All claims come from `gh api` reads on 2026-11-24; commands below. No state was mutated.
- The hard AI ban is the decisive risk: a "high merge probability" verdict is only valid if the code is entirely human-written. Any LLM-assisted draft inverts these verdicts to NO-GO.
- Neither candidate was reproduced locally (read-only mandate; no clone/build). #1285's fix shape is dictated in-thread so scoping needs no build; #1824's hardware race is unverified here and would need a HackRF Pro.
- Open-PR collision was checked by scanning full open-PR lists per repo and reading issue bodies/comments for "PR"/"working on it" claims — not by text search (the Search API rejected the cross-PR queries). A private or freshly opened duplicate could be missed.
- Merge counts use a 100-PR window sorted by update time; for these repos the window reaches back past 2026-09-25, but it is a sample, not full history. Hackrf's small absolute counts (3 merged / 1 community) mean its percentage is noisy.
- Facts were re-verified for the two shortlisted issues on 2026-11-24: #1285 (open, 2 comments, unassigned, labels `applet,memory-25q`) and #1824 (open, 0 comments, unassigned, label `bug`).

## Evidence commands

```bash
# identity
gh auth status

# owner resolution
gh api repos/mutable-instruments/modules   # 404
gh api repos/pichenettes/eurorack
gh api repos/GlasgowEmbedded/glasgow
gh api repos/greatscottgadgets/hackrf

# activity / cadence per repo
for repo in GlasgowEmbedded/glasgow greatscottgadgets/hackrf \
            greatscottgadgets/greatfet pichenettes/eurorack; do
  gh api "repos/$repo/pulls?state=closed&per_page=100&sort=updated&direction=desc" \
    --jq '[.[] | select(.merged_at != null and .merged_at >= "2026-09-25")] | length'
done

# candidates
gh api repos/GlasgowEmbedded/glasgow/issues/1285
gh api repos/GlasgowEmbedded/glasgow/issues/1285/comments
gh api repos/greatscottgadgets/hackrf/issues/1824

# policy (hard AI ban)
gh api repos/GlasgowEmbedded/glasgow/contents/docs/manual/src/contribute.rst \
  -H 'Accept: application/vnd.github.raw'
gh api repos/greatscottgadgets/hackrf/issues/1822/comments

# collisions and reject verification
gh api "repos/GlasgowEmbedded/glasgow/pulls?state=open&per_page=100"
gh api "repos/greatscottgadgets/hackrf/pulls?state=open&per_page=100"
gh api repos/GlasgowEmbedded/glasgow/commits/b6e401e8
```
