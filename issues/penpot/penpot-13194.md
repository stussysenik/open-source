# penpot #13194 — review: scope set-own-tokens-status to file level

Upstream: https://github.com/penpot/penpot/pull/13194
Target repo: penpot/penpot · Area: file schema validation (`validate.cljc`) · Action: review only
Status: COMMENT review posted 2026-11-20 after owner yes; verified on `GET /pulls/13194/reviews`

## Links

- PR: https://github.com/penpot/penpot/pull/13194 — open, base `develop`, head
  `alvorithm/penpot:issue-13180-change-type-page-scope@578a954c60a`, +30/−1 in 2 files
- Closes: https://github.com/penpot/penpot/issues/13180 —
  `Save schema check covers the whole file when a save switches the tokens source`
- Local diff: `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/pr13194.diff`
  (65 lines)
- Reviews at time of read: none
- PR body states AI-assisted with `AI-assisted-by: claude-opus-5-5`

## What the PR does

Adds `:set-own-tokens-status` to `file-level-change-types` (`validate.cljc:1040`), the set of
change types that touch no page. `touched-page-ids` (`:1044-1070`) defaults to `(reduced nil)`
for any type that is neither a known page-writing `case` branch nor in this set; nil makes
`validate-file-schema-affected!` (`:1072-1083`) fall back to a whole-file check. Adding the
type keeps such saves scoped to the file data outside the pages, like the sibling
`:set-tokens-status`.

Adds two tests: `validate-file-schema-affected!-checks-the-page-add-page-writes` (add-page
id taken from `:page` and `:id`) and `validate-file-schema-affected!-scopes-every-change-type`,
which walks `(sm/children cpc/schema:change)` and fails with the type name when that type
alone widens the check to the whole file.

## Findings

No blocking finding. The single-line change matches issue #13180's "Proposed fix" verbatim,
including the guard test it asks for:

- `set-own-tokens-status` is a real dispatch type in `changes.cljc::schema:change`
  (`:410-414`) with a file-level `process-change` method (`:1139-1141`) that writes tokens
  status on `data`, not a page. It belongs in `file-level-change-types`.
- Before the change, `set-own-tokens-status` is in the schema but in neither scope list, so
  it returns nil from `touched-page-ids` and forces the whole-file check the issue reports.
- Enumerated all 41 dispatch children of `schema:change` against the page-writing `case`
  branches plus `file-level-change-types`: with this addition the two sets match exactly,
  41/41, with no unhandled type and no stale entry. That is what makes the guard test pass.
- The guard test is behavior-level, not implementation-level: it uses an invalid page that
  the change does not write, so it fails if any future schema type is added without a scope.

Non-blocking observation: the add-page test (`:495-506`) uses `inject-invalid-page` to make
the stored `page2` invalid, then reads that page back as the change's `:page`. It proves the
scope extracts the id from `:page` and from `:id`, which is its purpose. It does not prove a
`:page` payload absent from `:data` is schema-checked, but `validate-file-schema-affected!`
checks `(:data file)` after changes are applied, so that is not the contract. No change asked.

## Verdict

`1 PASS — set-own-tokens-status writes file-level data and is a real schema change type — changes.cljc:410-414, :1139-1141`

`2 PASS — adding it to file-level-change-types removes the whole-file fallback — validate.cljc:1040, :1066-1068`

`3 PASS — all 41 schema change types are now scoped, so the guard test is satisfiable — validate.cljc:1033-1070, validate_test.cljc:532-547`

## Verification limit

Diff-only review. Source reads came from raw `develop` files via `curl`; no Clojure
toolchain locally, so tests were not run and the 41/41 coverage claim is from a static
enumeration, not a test execution. No fork branch and no code changed.

## Activity

- 2026-11-20 — Read the full 65-line diff; verified the change type and its file-level
  processor in `changes.cljc`, the `touched-page-ids` fallback in `validate.cljc`, enumerated
  all 41 schema dispatch types against the scope lists, and matched the tests to issue
  #13180's proposed fix; wrote this record. No code, no fork branch, no review posted.
- 2026-11-20 — Owner yes; posted the COMMENT review via `gh pr review 13194 --repo penpot/penpot --comment --body-file`. Verified `stussysenik COMMENTED` at `2026-11-20T02:02:19Z` on `GET /repos/penpot/penpot/pulls/13194/reviews`. Supersedes the hold above. No code, no commit, no push.
