# Repo structure

The layout is the contract. Read `README.md` and `AGENTS.md` before writing.

## Today — one campaign

```
open-source/
  AGENTS.md              rules, deltas only
  README.md              what, and the layout
  DOCS.md                the one ledger: Active + Tasks
  JOURNAL.md             why, append-only
  docs/
    process.md           how work is verified and reviewed
    problem-solution.md  dated campaign context and progress
    structure.md         this file
    decisions/           ADR-001, one decision per file
    reviews/             dated problem briefs before code
    mocks/
      README.md          index of all treatments
      <date>-<repo>-<n>/ one folder per open issue
  issues/                one record per issue, Linear-style, per-repo folders
    README.md            link-only rundown, grouped per repo
    paradev/             paradev records (9271, 6698, 9288, 8930, 9039, 9683, 4987)
    storybook/           storybook records + branch/PR map
    typegpu/             typegpu-3251 record, body draft, packet
    open-design/         open-design-9481 record + PR body
    argent/              argent records + patches (1969, 1971)
    payload/             payload records (19482); #19690 shortlist in docs/payload-first-pr.md
  targets/               research data, never copied target code
  tasks/lessons.md       corrections, read at session start
  notes/                 owner-written markdown, hands-off
    README.md            signpost only
```

## Workspaces — one branch per in-flight change

| Work | Clone | Branch | State |
|---|---|---|---|
| Campaign ledger | `~/Desktop/open-source` | `main` | docs, issues, evidence |
| Paradev #9271 | `~/Desktop/paradev` | `fix/sidebar-pinned` | code at `240aca093`, no PR |
| Open Design #9481 | `~/Desktop/open-design` | `fix/design-files-tab-close-pr1` | PR [#9490](https://github.com/nexu-io/open-design/pull/9490) open, commits `fdc80b8`+`087f401`; perf/exclusion commits local |
| Storybook #37381 | `~/Desktop/storybook` | `fix/story-sort-error-file` | PR #37487 open on `next`, fork `stussysenik/storybook` |
| Storybook #37377 | `~/Desktop/storybook` | `fix/storybook-37377-ts-declared-version` | PR #37488 open on `next`, same fork |
| TypeGPU #3251 | `~/Desktop/typegpu` | `fix/array-type-mismatch` @ `f878d81` | PR #3389 open, source + built suites green, issue fully fixed |
| payload #19690 | `~/Desktop/payload` | `fix/doc-controls-narrow-viewport` @ `a11107d6bf` | PR #19695 open on `3.x`, fork `stussysenik/payload` |
| payload #19482 | `~/Desktop/payload` | `fix/storage-vercel-blob-server-entry` @ `4fb3e00d46` | PR #19696 open on `3.x`, fork `stussysenik/payload` |
| oxcaml #8111 | `~/Desktop/oxcaml` | `fix/flambda2-switch-dedup` @ `c5ab6dfc45` | PR [#8185](https://github.com/oxcaml/oxcaml/pull/8185) open on `main`, fork `stussysenik/oxcaml`, MERGEABLE |
| RNGH #4703 | `~/Desktop/react-native-gesture-handler` | `docs/native-gesture-disallow-interruption` @ `0448babc` | PR [#4705](https://github.com/software-mansion/react-native-gesture-handler/pull/4705) open on `main`, fork `stussysenik/react-native-gesture-handler` |
| starknet.py #1738 | `~/Desktop/starknet.py` | `ci/typo-checks` @ `892bf089` | PR [#1756](https://github.com/software-mansion/starknet.py/pull/1756) open on `development`, fork `stussysenik/starknet.py` |
| enriched-markdown #1208 | `~/Desktop/enriched-markdown` | `fix/android-inline-style-state` @ `aa9238c4` | PR [#1219](https://github.com/software-mansion/enriched-markdown/pull/1219) open on `main`, fork `stussysenik/enriched-markdown` |

A fork is created only when the owner authorizes a PR. No worktree is open:
there is one in-flight change per clone. Never edit one repo's source from
another repo's session. Each change gets its own branch and its own issue
record under `issues/`.

## Why files sit where they do

- Root files are the six roles: what, board, why, rules, learning.
- `issues/` is the per-ticket record. Each file carries links, context, a dated
  activity log, and the outcome. It is the file to reopen later.
- `docs/` holds long-lived process and reasoning, not task progress.
- `docs/mocks/` holds the full treatment of each open issue. One folder per
  issue; see "Mock treatments" below.
- `targets/` holds measured research data. Never copy a target's code here.
- `notes/` belongs to the owner. The agent never edits it without asking.

## Mock treatments

Each open issue gets one folder under `docs/mocks/`, named
`<YYYY-MM-DD>-<repo>-<issue>`. The folder is the whole treatment: an engineer
reads it top to bottom without opening the upstream issue.

```
2026-11-16-paradev-9683/
  README.md      problem → root cause → solution → scenario table → verification → gaps → links
  scenarios.md   full numbered scenarios: setup, steps, before, after, evidence
  mock.html      self-contained zero-setup browser replay of those scenarios
  shot.png       captured render of the mock (real-*.png where a real app was used)
```

Order inside a file is fixed across all folders. `README.md` is the index and
the verdict; `scenarios.md` is the detail; `mock.html` is the interactive
replay. The before/after control in the mock is the same commit pair named in
the README. Colour marks state only; the chrome is monochrome.

The exemplar is `docs/mocks/2026-11-16-paradev-9683/` — match it before adding
a new folder. Mocks are throwaway: they are never imported by product code, and
undo is deleting the folder.

## Enforcement

The tree above is the contract — these rules make it one:

- **Every file type has exactly one home.** Issue records + patches →
  `issues/<repo>/`. Process and reasoning → `docs/`. Measured data →
  `targets/`. Corrections → `tasks/lessons.md`. Owner notes → `notes/`
  (hands-off). Root carries the six roles only: README, DOCS, JOURNAL,
  LEARNING, AGENTS, RULES, plus `.gitignore`.
- **A new top-level entry or `docs/` subfolder needs owner yes.** A new
  per-repo `issues/` folder does not — it follows the existing pattern.
- **Before any change, `git status --short`.** Strays at the root (e.g.
  `server.log`) are offered for deletion or the right folder — never
  silently committed.
- **Check the contract mechanically:**
  `git ls-files | cut -d/ -f1 | sort | uniq -c`
  and compare against the allowed set above. A file outside it is a defect
  in the commit that landed it.
- **Folder moves are journal moves:** `git mv`, path sweep in the living
  docs (README, DOCS, `issues/README.md`, `docs/mocks/*`), one JOURNAL
  line; `JOURNAL.md`'s historical paths stay as written.
- **This file and `README.md`'s Layout section drift → defect.** Layout
  changes edit both in the same commit.

## If a second project appears

Do not duplicate the root files silently. Propose the layout and get an owner
yes first; `AGENTS.md` is updated in the same change.

The likely shape is one folder per project with its own ledger:

```
open-source/
  README.md              index of projects
  AGENTS.md              shared deltas
  JOURNAL.md             shared decisions
  projects/
    paradev/
      DOCS.md            this project's one ledger
      issues/
      targets/
      docs/
    next-project/
      DOCS.md            a second ledger, for a second project
      issues/
      targets/
      docs/
  notes/                 still owner-written, hands-off
```

One ledger per project, never two for the same project. A new top-level folder
needs owner yes. `notes/` stays at the root so owner markdown never moves.
