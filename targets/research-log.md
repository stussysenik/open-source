# Research log

## 2026-11-16 — discovery

- Read all 1,032 starred repos. Language mix: 247 TypeScript, 140 JavaScript,
  111 Python, 77 Rust, 51 C++, 21 Clojure, 86 untyped.
- Filtered to 104 active frontend candidates (2k–80k stars, pushed after
  2026-09-01, frontend keywords in name or description).
- Scanned 24 famous frontend repos outside the star list.

## Method

Merge latency = median hours from PR `createdAt` to `mergedAt` on the most
recent 50–60 merged PRs per repo. Excluded bot logins, dependency/version
bumps, and owners, members and collaborators. The number measures maintainer
responsiveness, not review quality.

Raw output: `merge-speed.csv` (76 repos).

## Policy findings

- `penpot/penpot` — AI-assisted work allowed with human review. DCO sign-off
  required. `contribution welcome` label is the claim signal; `good first
  issue` alone needs a maintainer go-ahead in the issue.
- `onlook-dev/onlook` — contributing guide is off-repo; check before starting.
- `anomalyco/opencode` — base on `dev`. Short PR description in your own words;
  long AI-written descriptions may be ignored.
- `thesysdev/openui` — open an issue and get maintainer approval before any PR.
- `storybookjs/storybook` — AI allowed if the tool is disclosed. Fully
  autonomous PRs close after 3 days.
- `immich-app/immich` — bans LLM-written PRs and auto-closes AI fixes on
  `good first issue`.
- `PostHog/posthog` — fork PRs cannot merge directly; an engineer recreates the
  change and credits you as co-author.
- `mistralai/mistral-vibe` — CONTRIBUTING.md rejects community PRs outright.

## Rejected on speed

`shadcn-ui/ui` 1477h, `radix-ui/primitives` 828h, `GraphiteEditor/Graphite`
808h, `nuxt/nuxt` 473h, `decaporg/decap-cms` 453h, `lit/lit` 404h,
`floating-ui/floating-ui` 373h, `bvaughn/react-virtualized` 301h,
`getredash/redash` 1447h, `stackblitz-labs/bolt.diy` 2569h.

## 2026-11-18 — PostHog queue check (all lanes closed)

Owner asked to "get some PostHog issues done"; a live audit of all three queues
found no viable lane. Primary source `PostHog/posthog` CONTRIBUTING.md: "Fork
pull requests get no backend CI run, so they cannot merge as they are. After
review, a PostHog engineer re-creates the change... merged commit lists you as
a co-author." No authored merge record; reviews trail 2 days–2 weeks behind the
Support Hero rotation.

`PostHog/posthog` `good first issue` — all five dead: #76233 fixed by migration
(3 "safe to close"), #76278 already implemented, #26621 has complete PR #57345
since May, #76277 two stale-closed PRs plus a "may already be working on it"
bot note, #1289 a 2020 issue a prior agent flagged too ambiguous/risky.

Fresh `bug` issues almost all carry: "PostHog self-driving picked up this
issue... Somebody may already be working on it, so ask before you start a fix."
Competing PRs: #137425 → #137453, #132075 → #132229 / #135207. #129620 is the
only clean one and needs internal PostHog session data to reproduce.

`PostHog/posthog-js` bugs are claimed too: #5770 → PR #5772, #5695 → PR #5704,
#5785 → PR #5798. #5211 (`$el_text` joins text nodes with no space) is a
three-repo coordinated change (SDK + toolbar copy + server matcher) with open
design questions — not a fast PR.

Verdict: engineering surface closed; co-author credit only. No repo cloned, no
code written, no PR opened.
