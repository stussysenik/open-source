# penpot #12926 — review: browser-independent MCP document reads

Upstream: https://github.com/penpot/penpot/pull/12926
Target repo: penpot/penpot · Area: MCP + backend `get-mcp-document` · Action: review only
Status: review posted 2026-11-19 (COMMENTED, no code changed)

## Links

- PR: https://github.com/penpot/penpot/pull/12926 — draft, base `develop`, head `issue-12760`, +771/−11 in 9 files
- Spec: https://github.com/penpot/penpot/issues/12760 — "Support browser-independent headless MCP document access"
- Local diff: `/tmp/pr12926.diff` (915 lines)
- Posted review: `gh pr review 12926 --comment` as `stussysenik`, confirmed via `GET /pulls/12926/reviews`

## What the PR does

Adds a read-only `get_document` MCP tool backed by a new backend RPC `get-mcp-document`:
discovery of teams/projects/files, plus pages/shapes summaries from the persisted file.
Token auth, per-resource permission checks, repeatable-read transaction, revn:vern snapshot
with stale-continuation rejection, stable UUID-tie pagination, and fail-closed org SSO.

## Review verdict

Solid, well-scoped read-only first milestone for issue #12760. No data-corruption defect found.
Eight findings posted, split 3 spec / 5 standards-implementation:

1. Auditability gap — the issue names it; the new namespace emits no audit event.
2. Discovery pagination has no snapshot/conflict token, so a walk can mix states with no signal (issue item 3).
3. Fail-closed SSO blocks the headline use case for SSO tenants; `:admin-console` gate needs confirming.
4. `deleted_at` selected in the metadata query but never tested.
5. 2 MB guard collapses size/timeout/parse errors into one message.
6. `DocumentQuery` is a third copy of the six-field schema (besides GetDocumentArgs + malli).
7. `:document-changed` → 409 is mapped globally; confirm intended.
8. Nit: block-comment capitalisation in `Document.test.ts`.

Praised: per-resource permissions, blocked/inactive profile and revoked-token rejection,
no hydration on invalid continuations (test asserts zero `get-file` calls), read-only txn,
stable tie-breaking.

## Verification limit

Diff-only review. No Clojure/Rust toolchain locally, so the backend test suite was not run;
the review says so explicitly. We are not a penpot collaborator (403 on `/collaborators/stussysenik/permission`),
but `gh pr review --comment` succeeded without write access — no need for a plain issue comment.

## Activity

- 2026-11-19 — Read the full 915-line diff, mined issue #12760 and penpot standards, ran two parallel
  code-review sub-agents (Standards + Spec), spot-verified every finding against the diff, and posted
  an 8-item COMMENTED review on PR #12926. No code, no fork branch, no merge.
