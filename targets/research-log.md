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
