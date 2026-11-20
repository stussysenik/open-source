# penpot #12658 — review: copied state only after a successful clipboard write

Upstream: https://github.com/penpot/penpot/pull/12658
Target repo: penpot/penpot · Area: inspect copy button (`copy_button.cljs`) · Action: review only
Status: analysis on disk 2026-11-20; posting held on owner yes

## Links

- PR: https://github.com/penpot/penpot/pull/12658 — open, base `develop`, +114/−6 in 5 files
- Fixes: issue #12648 (from the new test namespace docstring: "the button used to show the
  copied tick anyway" on insecure origins)
- Local diff: `/tmp/pr12658.diff` (193 lines)
- CI: only `triage` check fails (`require-milestone.yml` gate); no build/test run
- Reviews at time of read: 1 — EvaMarco `CHANGES_REQUESTED`: tested locally, tooltip and error
  toast work; asks for a **rebase** because the branch conflicts with `develop` in `en.po` and
  `es.po` (develop changed the `#:` line ref of `errors.clipboard-not-implemented`)

## What the PR does

Adds `copy-text`, which writes through `clipboard/to-clipboard` and calls `on-copied` only in the
success `.then` handler. A failed write emits an `:error` toast via `ntf/show` with
`clipboard/error-message` (or `errors.clipboard-copy-failed`) and never shows the copied tick.
`copy-button*` moves the tick/`tm/schedule` state into that success callback. Adds
`frontend_tests/ui/copy_button_test.cljs` covering unavailable clipboard, rejected write, and
success, and registers it in `runner.cljs`.

## Findings

1. **FYI — no source-level defect found.** All boundaries checked against raw `develop` source:
   `to-clipboard` always returns a Promise and rejects with a clear Error on insecure origins
   (`app/util/clipboard.cljs:103-119`); `error-message` returns nil for generic errors, so the
   generic toast is the right fallback (`:266-274`); `ntf/show` takes one map with
   `:content/:level/:type/:position/:timeout` (`app/main/data/notifications.cljs:57-62`); the
   success callback still calls `on-copied` with the click event, so existing callers such as
   `inspect/code.cljs:326-328` keep their contract. Two-arity `.then` keeps a thrown
   `on-copied` from being mislabeled as a clipboard failure.
2. **FYI — the only remaining blocker is the maintainer's rebase request**, already on the PR.
   Diff-only review cannot confirm whether the conflicts are resolved; nothing in this batch
   changes that.
3. **FYI — behavior is not self-graded.** EvaMarco reported a local test with a screenshot;
   no local toolchain was used here.

## Verified good

- Tick and `tm/schedule` are inside the success path, so a failed write no longer flashes success —
  the reported bug.
- New test stubs `st/emit!` and `navigator.clipboard` using the established fixture pattern in
  `frontend_tests/util_clipboard_test.cljs:22-33`; it covers both specific and generic messages.
- `errors.clipboard-copy-failed` added to `en.po` and `es.po`, registered in `runner.cljs` twice
  (require list and test list), so the test actually runs.

## Verdict

`1 PASS — no source-level defect in the diff — clipboard.cljs:103-119/266-274, notifications.cljs:57-62`

`2 FYI — rebase still required — EvaMarco CHANGES_REQUESTED, en.po and es.po conflict with develop`

## Verification limit

Diff-only review. Source reads came from raw `develop` files and the PR diff via `curl`/`gh`;
no ClojureScript toolchain or browser locally, so no test or build was run. Maintainer's local
test is cited, not repeated.

## Activity

- 2026-11-20 — Read the full 193-line diff, verified the clipboard and notification contracts
  against raw `develop` source and read the existing maintainer review; wrote this record. No code,
  no fork branch, no review posted.
