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
- `PostHog/posthog` — fork PRs cannot merge directly.
- `mistralai/mistral-vibe` — no community PRs.
- `shadcn-ui/ui` 1477h, `radix-ui/primitives` 828h, `nuxt/nuxt` 472h,
  `mui/material-ui` 139h — too slow to be worth the ramp.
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

## Added 2026-11-26 — owner request

- `Qiskit/qiskit` — CONTRIBUTOR FRIENDLY WITH GATES. Squash, 11.6d median,
  mandatory CLA, full fork CI, reno notes, AI disclosure template.
  "It is forbidden to allow an agent to post any content autonomously to the
  Qiskit repository" — owner submits. Pick #17459. Conventions:
  `docs/qiskit-pr-conventions.md`.
- `FreeCAD/FreeCAD` — SLOW, DISCLOSED-AI ALLOWED. Mixed merge method, 21.7d
  median, no CLA/DCO, mandatory `Assisted-by:` trailers, required macOS/Windows
  CI gated behind maintainer `Approved:` labels. AI policy requires human
  presentation. Pick #34572. Conventions: `docs/freecad-pr-conventions.md`.
- Both: local build blocked at 886 MiB free (started at 3.4 GiB). Evidence:
  `docs/research/2026-11-26-freecad-qiskit-preflight.md`.
