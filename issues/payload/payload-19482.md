# payload #19482 → PR #19696 — storage-vercel-blob `./server` entrypoint

Status: published 2026-11-18 as PR #19696 against `upstream/3.x`; all gates green
on the exact tree. PR open, un-merged.
Issue: https://github.com/payloadcms/payload/issues/19482
Repo: `payloadcms/payload`. Base branch: `upstream/3.x` `163db4bbfc`.
Clone `~/Desktop/payload`, branch `fix/storage-vercel-blob-server-entry`.
Fork `stussysenik/payload`. Local-only overrides in the clone (`payload.db`,
`test/a11y/payload-types.ts`, `tsconfig.base.json`) stay unstaged.

## The bug

`@payloadcms/storage-vercel-blob` statically imports `getClientUploadRoute`,
which imports `handleUpload` from `@vercel/blob/client`. That module reads
`process.env.VERCEL_URL` at load time. With `clientUploads: false` the callback
route is never used, yet the import chain still adds a deployment-hostname
dependency to cached CMS functions. A hostname-only change then misses an
otherwise unchanged cache entry. Cache-reuse/performance only — no stale
content or failed uploads.

Dependency chain from the issue:

```text
storage-vercel-blob/dist/index.js
  → getClientUploadRoute.js
  → @vercel/blob/client
  → callback URL resolver reads VERCEL_URL
```

Confirmed locally: `node_modules/.pnpm/@vercel+blob@2.3.1/.../dist/client.js:311`
reads `process.env.VERCEL_URL`.

## Fix

The issue's own "possible fix": an explicit `/server` entrypoint that shares
the plugin and adapter but excludes `getClientUploadRoute`. Root and `/client`
keep current behavior.

1. Extract the plugin body into `src/plugin.ts` with a shared
   `createVercelBlobStorage({ options, serverHandler? })` builder. No client
   import. `initClientUploads` runs only when a `serverHandler` is supplied.
2. `src/index.ts` — thin wrapper passing `getClientUploadRoute(...)` as the
   server handler; re-exports the options type. Behavior unchanged.
3. `src/exports/server.ts` — thin wrapper calling the builder with no server
   handler; re-exports the options type. Never touches `@vercel/blob/client`.
4. `package.json` — add `./server` to `exports` and `publishConfig.exports`.
5. `src/exports/server.spec.ts` — mock `@vercel/blob/client` to throw on
   import, then dynamically import `server.ts`. RED before the split, GREEN
   after.
6. `src/index.spec.ts` — proves root registers the client-upload endpoint and
   `/server` does not. `README.md` — one bullet making `/server` discoverable.

## Verification

RED first: `pnpm vitest run --project unit packages/storage-vercel-blob/src/exports/server.spec.ts`
failed because `getClientUploadRoute.ts:8` imported `@vercel/blob/client`
through the throwing mock. GREEN after the split: same command, 1 passed.

Full gates on the exact tree (`PAYLOAD_DATABASE=sqlite`, no MongoDB):

- Focused server spec: 1 passed.
- `pnpm vitest run --project unit packages/storage-vercel-blob`: 5 files, 12 tests passed.
- `pnpm test:unit`: 2604 passed / 4 skipped / 0 failed.
- `pnpm lint` (package): clean.
- `pnpm exec prettier --check "src/**/*.ts" package.json`: clean.
- `pnpm build:storage-vercel-blob`: 5/5 tasks successful, 17 files compiled.

Two transient 5s timeouts appeared under full parallel load
(`create-payload-app/src/lib/ast/payload-config.spec.ts`, then `server.spec.ts`);
both pass in isolation (`payload-config.spec.ts` 20/20). `server.spec.ts` got an
explicit `30_000`ms timeout for its heavy dynamic import; the final full-suite
rerun was green.

Compiled chain proof: `dist/exports/server.js` imports only `../plugin.js`. The
`/server` chain (`server.js`, `plugin.js`, `adapter.js`) has no runtime
`@vercel/blob/client` import and no `VERCEL_URL` read. Only root
`dist/getClientUploadRoute.js` and `dist/client/...` still import it. Comments
in `.d.ts`/`.map` mention it but are not runtime.

## Claim check

Open, 0 comments, labels `Bug`/`Payload-OSS`, filed 2026-11-10. Unclaimed by
both open-PR number search (`gh search prs ... "19482"` empty) and a diff of
all open PR bodies against the issue list (2026-11-18). GitHub search
rate-limited mid-scan; PR-body diff is the fallback. Recheck immediately before
publishing.

## Activity

- 2026-11-18 — Opened this record. Selected #19482 after payload's newer 3.x
  bugs were all claimed within hours, already fixed in local 3.94.0, or
  v4-only / product decisions. Issue's proposed fix matches the planned split.
  Branch cut from `upstream/3.x`. No code, push or PR yet.
- 2026-11-18 — RED confirmed at `getClientUploadRoute.ts:8`; extracted shared
  builder, added `/server` entry + export map + tests + README bullet. GREEN on
  focused and package suites. Two load-time timeouts traced to the 5s default
  and fixed with an explicit timeout on the heavy import; full `pnpm test:unit`
  then 2604/0. Lint, prettier and package build clean; compiled `/server` chain
  has no client import. Committed as signed `4fb3e00d46`. Final claim recheck
  clean (open, 0 comments, no open PR references it).

- 2026-11-18 — Owner yes to publish. Pushed signed `4fb3e00d46` to fork
  `stussysenik/payload` (`fix/storage-vercel-blob-server-entry`) and opened PR
  #19696 against `payloadcms/payload:3.x` with the `### What?/Why?/How?` body,
  verification notes and `Fixes #19482`. PR open, un-merged.

## Learning

- 2026-11-18 — A static import of `@vercel/blob/client` reads `VERCEL_URL` at
  module load, so a disabled feature still creates a hostname cache dependency.
- 2026-11-18 — A structural "module must not import X" test needs a throwing
  mock plus a dynamic import; a 2s import under load can exceed the 5s default,
  so give it an explicit timeout in the full suite.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Step 4 — Published as PR #19696;
  complete pending maintainer review.
