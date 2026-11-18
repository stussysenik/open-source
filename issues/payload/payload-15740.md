# payload #15740 → PR #19698 — root `upload` serialized into the client config

Status: published 2026-11-18 as PR #19698 against `upstream/3.x`; all gates green
on the exact tree. PR open, un-merged.
PR: https://github.com/payloadcms/payload/pull/19698
Signed commit `d3d85e7efa` on branch `fix/client-config-safe-filenames-regexp`,
fork `stussysenik/payload`, base `upstream/3.x` `163db4bbfc`.
Issue: https://github.com/payloadcms/payload/issues/15740
Clone `~/Desktop/payload`. Local-only overrides in the clone (`payload.db`,
`test/a11y/payload-types.ts`, `tsconfig.base.json`) stay unstaged.

## The bug

Setting `upload.safeFileNames` to a `RegExp` in `payload.config.ts` makes
`/admin` throw:

```
Error: Only plain objects, and a few built-ins, can be passed to Client
Components from Server Components. Classes or null prototypes are not supported.
  {safeFileNames: RegExp, adapters: []}
                  ^^^^^^
```

The object in the error is the **root-level `config.upload`**, typed
`SanitizedConfig.upload = { adapters: string[] } & FetchAPIFileUploadOptions`.
It is a server-only multipart-parser options bag — RegExp values, adapter
instances, callback functions. `createClientConfig` in
`packages/payload/src/config/client.ts` iterates every root config key and,
because `upload` was not in `serverOnlyConfigProperties`, copied the whole bag
into the client config. Next.js then tried to serialize the RegExp across the
server/client boundary and threw.

The `adapters: []` in the reported object is the discriminator: collection-level
`collection.upload` has no `adapters`. An earlier attempt to fix
`packages/payload/src/collections/config/client.ts` was reverted — wrong object.

## Fix

Two lines in `packages/payload/src/config/client.ts`:

1. Add `'upload'` to `ServerOnlyRootProperties` (the `Pick<SanitizedConfig, …>`
   type).
2. Add `'upload'` to `serverOnlyConfigProperties` (the runtime skip list).

`createClientConfig` now skips the key entirely. No client code reads root
`config.upload`; it is multipart parsing and storage-adapter wiring, both
server-only. Root and collection upload behavior is unchanged.

Plus `packages/payload/src/config/client.spec.ts`: builds a minimal sanitized
config with `upload: { adapters: [], safeFileNames: /[^a-z0-9]/gi }` and asserts
the client config has no `upload` property.

## Verification

RED first: `pnpm vitest run --project unit packages/payload/src/config/client.spec.ts`
failed with `expected { … } to not have property "upload"`, received
`{ "adapters": [], "safeFileNames": /[^a-z0-9]/gi }` — the exact issue signature.
GREEN after the two-line fix: same command, 1 passed.

Gates on the committed tree (`PAYLOAD_DATABASE=sqlite`, no MongoDB):

- Focused `config/client.spec.ts`: 1 passed.
- `pnpm test:unit`: 240 files passed / 1 skipped, 2602 tests passed / 4 skipped / 0 failed.
- `pnpm build:payload`: tsc clean, 761 files compiled, bundled `.d.ts` built.
- `pnpm exec prettier --check` on both changed files: clean.
- `pnpm exec eslint` on both changed files: 0 errors, 4 pre-existing `any` warnings on untouched lines.

Two intermediate full-suite runs hit 1–2 five-second timeouts in
`packages/create-payload-app/src/lib/create-project.spec.ts` under parallel
load; that file passes in isolation (6 passed / 14.91s) and the final full-suite
rerun was clean. Unrelated to this change — no unrelated test file was edited.

## Claim check

Open, 0 comments, label `area: core`, filed 2026-02-24. Unclaimed by open-PR
number search (`"15740"`, `"safeFileNames"`, `"client config RegExp"` — all
empty), the open-PR body index (`payload-open-prs.tsv`, 1008 PRs), and
`gh search prs`. Branch absent on fork. Rechecked 2026-11-18 immediately before
commit; recheck again before publishing.

## Activity

- 2026-11-18 — Opened this record. Selected #15740 as the third PR after a sweep
  of unclaimed non-v4 issues; most newer 3.x bugs were claimed within hours,
  already fixed in local 3.94.0, or features. Branch cut from `upstream/3.x`.
  No code, push or PR yet.
- 2026-11-18 — First test targeted `collection.upload.safeFileNames`; RED/GREEN
  passed but `pnpm build:payload` failed because `safeFileNames` is not a typed
  field of `SanitizedUploadConfig`. Root cause corrected to root-level
  `config.upload`; the collection edit was fully reverted.
- 2026-11-18 — Retargeted test to `createClientConfig`. RED reproduced the
  exact issue object `{ adapters: [], safeFileNames: /[^a-z0-9]/gi }`. Added
  `'upload'` to the two server-only lists in `config/client.ts`; GREEN, and
  build passed. Full unit gate finally 2602/4/0 after two intermediate flaky
  `create-project.spec.ts` timeouts (file green in isolation). Committed as
  signed `d3d85e7efa`. Final claim recheck clean. Publishing still owner-gated.
- 2026-11-18 — Owner yes to publish. Final claim recheck clean (open, 0
  comments, label `area: core`, no open PR references it, branch absent on
  fork). Pushed signed `d3d85e7efa` to fork `stussysenik/payload` branch
  `fix/client-config-safe-filenames-regexp` and opened PR #19698 against
  `payloadcms/payload:3.x` with the `### What?/Why?/How?` body, verification
  notes and `Fixes #15740`. Verified on GitHub: base `3.x`, 1 commit, 2 files,
  maintainer edits on, open, un-merged. PR open, un-merged.

## Learning

- 2026-11-18 — A server/client config sanitizer must whitelist by the *shape*
  of the object, not the field name: `safeFileNames` lives on the root
  `config.upload` bag, so the right fix is to skip the whole root key, not to
  filter one field on `collection.upload`.
- 2026-11-18 — A passing unit test can still hide a wrong target; the strict
  declaration build caught that `safeFileNames` was not on the edited type.
  GREEN alone is not the verdict when the diff edits a typed boundary.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Step 4 — Published as PR #19698;
  complete pending maintainer review.
