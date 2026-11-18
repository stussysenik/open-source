# Target shortlist

Merge latency = median `createdAt` to `mergedAt` on recent community PRs,
excluding bots, dependency bumps, and org members. Measured 2026-11-16.

| Repo | Stars | Median | <=24h | Community PRs | Starter issues |
|---|---|---|---|---|---|
| `onlook-dev/onlook` | 27k | 0.3h | 91% | 43 | 2 GFI, 15 help wanted |
| `fuma-nama/fumadocs` | 14k | 0.6h | 100% | 19 | none open |
| `thesysdev/openui` | 15k | 1.6h | 77% | 60 | 7 GFI, 11 help wanted |
| `reduxjs/redux-devtools` | 14k | 2.0h | 83% | 23 | none labeled |
| `nexu-io/open-design` | 107k | 2.4h | 65% | 49 | 12 GFI, 12 help wanted |
| `penpot/penpot` | 62k | — | — | many | `contribution welcome` |
| `anomalyco/opencode` | 227k | — | same day | many | none labeled |

## Rejected

- `immich-app/immich` — bans LLM-written PRs.
- `PostHog/posthog` — fork PRs cannot merge directly (co-author credit only).
  Live 2026-11-18: all five `good first issue` dead, every fresh bug pre-researched
  by the `self-driving` bot and mostly PR-claimed within a day; satellite
  `posthog-js` bugs also claimed. Evidence: `targets/research-log.md` §2026-11-18.
- `mistralai/mistral-vibe` — no community PRs.
- `shadcn-ui/ui` 1477h, `nuxt/nuxt` 472h — too slow to be worth the ramp.
- `radix-ui/primitives` — 0 community merges in 30d to 2026-11-18, last `main`
  commit 2026-10-14, 156 open PRs; ~1194h median over 60–90d. The old 828h
  figure is not reproducible from primary data. Evidence:
  `docs/research/2026-11-18-radix-primitives-target-check.md`.
- `mui/material-ui` — 168.7h median in 30d to 2026-11-18 (189.8h substantive),
  15% of substantive PRs under 24h, 21 CI checks, stale bot, 0 open
  `good first issue`. The old 139h figure is superseded. Evidence:
  `docs/research/2026-11-18-mui-material-ui-target-check.md`.
- `carbon-design-system/carbon` — 130.8h median in 30d to 2026-11-18, 17%
  under 24h; DCO plus 2 developer and 1 design approval on visual changes.
  Evidence: `docs/research/2026-11-18-carbon-target-check.md`.
- `facebookresearch` (org) — 104 stale `good first issue` issues, newest
  2025-07; faiss 1 and xformers 0 community merges in 30d; Meta CLA required.
  Evidence: `docs/research/2026-11-18-facebookresearch-org-check.md`.

## Playbook sweep 2026-11-17

Applied the §2/§7/§10 gates to every candidate. onlook reject reaffirmed.
Adopted fumadocs as the next target (needs its own mine before first PR).
Held openui (author_association check needed). penpot and opencode moved to
WATCH (open lanes, verify CLA/CI first). Details and sources:
`docs/research/2026-11-17-playbook-sweep-shortlist.md`.

## Watch 2026-11-18

- `google-deepmind/mujoco_warp` — WATCH. 15 community PRs merged in the 30d to
  2026-11-18, median 179h, three under 24h; no labeled starter issues. Google
  CLA plus an `AGENTS.md` ban on AI co-authors; unclaimed bugs #1981 and #1971.
  Evidence: `docs/research/2026-11-18-google-deepmind-org-check.md`.
