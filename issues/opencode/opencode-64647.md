# opencode #64647 — unit tests resolve solid-js's server build

Status: PUBLISHED 2026-11-18 as PR #64701, open, against `anomalyco/opencode:dev`.
Local branch `client-unit-conditions` in `~/Desktop/opencode`, commits `31ffbd1` + `81303c1`.
Fork `stussysenik/opencode` branch `client-unit-conditions`. Issue:
https://github.com/anomalyco/opencode/issues/64647
PR: https://github.com/anomalyco/opencode/pull/64701

## Selection evidence

- Issue open, `reproduced`, updated 2026-11-18. Bot reproduced on `dev` with
  bun 1.4.2 and confirmed `solid-js@1.9.17` has no `solid` export condition.
- No open PR referenced the issue; no human verbal claim. Bot said a maintainer
  would take it, then offered two options without claiming either.
- Nearby candidates rejected: #64519 has a verbal patch claim, #64464 and
  #64415 have candidate fixes/claims, #64661/#64649/#64607/#64317 already have
  open PRs.
- `docs/opencode-conventions.md` dated 2026-11-18, so no re-mine was due.

## RED→GREEN

- RED: added the issue's probe under `packages/app/src`, ran
  `bun test --conditions=solid ... ./src/probe-solid.test.ts`:
  `solid: .../solid-js/dist/server.js`, memo stayed at `2`, exit 1. Same probe
  with `--conditions=browser` resolved `dist/solid.js`, memo became `4`, exit 0.
  Probe removed after the measurement.
- Fix: `test:unit` and `test:unit:watch` use `--conditions=browser`.
- Five composer assertions compared store-proxy objects with `toMatchObject`,
  which fails on the client build's extra fields; they now compare plain data
  through a JSON round-trip. No product code changed.
- Permanent regression: `src/runtime/solid-reactivity.test.ts` asserts the
  resolved build path and that a signal write updates a memo.

## Gates

- Full `test:unit` with browser conditions: 2772 pass, 0 fail, 9831 expect()
  calls, 281 files, exit 0.
- `bun run check` 35/35; oxlint clean on changed files; pre-push hook green.

## Records

- CLA none for opencode. Local identity already
  `stussysenik <35629779+stussysenik@users.noreply.github.com>`.
- Bot review: PASS, one Nit to use `unwrap` instead of a JSON round-trip.
  Adopted in `81303c1`; reply `6985180465` posted. Re-check the next review
  before any merge claim.
