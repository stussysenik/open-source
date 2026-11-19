# OxCaml fix-PR conventions

What `oxcaml/oxcaml` expects for a small compiler fix PR. Mined 2026-11-19
from the 30 most recent merged PRs (`gh api repos/oxcaml/oxcaml/pulls?state=closed&
per_page=100&sort=updated&direction=desc`), plus six full review threads,
three closed-unmerged PRs, and the CI workflow files. Re-mine after 2026-12-03
or when a review contradicts this. Read before any commit, PR, review reply,
or issue comment in this target.

## Merge mechanics

- **Squash**, single parent. #8064's merge commit `731b3a44` has one parent;
  its 10 commits landed as one. Our single commit needs no reshaping.
- No root PR template, no root `CONTRIBUTING.md` (only `stdlib/CONTRIBUTING.md`),
  no community profile file. Body is prose derived from the owning issue and
  local evidence; short bodies are normal (#7991 is "As per title.").
- Labels are topical, maintainer-applied, not a gate: `flambda2` (#7480,
  #8135), `dwarf and debugging` (#8064), `bug`, `backend`, `cfg`, `fuzzer`.
  Many PRs carry none. Area labels may be added by maintainers after opening.
- `100% vibe` exists (pink, no description) and sits on merged community PRs
  (#7515, #7991, #7990, #8009). AI-written work does merge here. Never
  self-apply it.
- Title style: short, lowercase after an optional `area:` prefix —
  `reaper: prevent a bug in types_rewriting when recovering sources`,
  `flambda: Store free_names and cost_metrics on rebuilt expressions`.

## Review culture — technical, not ceremonial

Reviewers seen: `xclerc`, `mshinwell`, `bclement-ocp`, `Ekdohibs`,
`TheNumbat`. Inline comments are concrete and about the code: "Stale comment",
"This feels a bit expensive to check, since simplified_named should already
check that", "Couldn't we lift the defining_expr... Otherwise we reallocate one
each time" (#7480, all in `middle_end/flambda2/simplify/expr_builder.ml`).
#8064 drew CHANGES_REQUESTED from `xclerc` over abstract types, then two
APPROVEDs. Approval can be "just some minor things, no need for reapproval
before merging" (#7836). Expect real scrutiny of the diff, not process theater.

None of the three sampled closed-unmerged PRs was rejected on principle:
#8052 "To be superceded by #8066", #6305 a stale merge ping, #5425 a checklist
bot comment. The risk here is a technical objection, not a policy gate.

### AI disclosure is accepted and has precedent

#8064's PR body carries `🤖 Generated with [Claude Code]`, and an inline reply
in that PR is explicitly headed "*(Written by an AI agent, Claude, working on
this PR on behalf of the author.)*". `.github/claude-code-security.md` states
the two Claude workflows are propose-only: Claude never pushes; changes come
back as suggestions a human applies. Disclose AI tooling in the PR body. No
in-thread posting is needed for the disclosure.

## Fork CI

- `build.yml`: runs on `pull_request` (forks included), read-only token, wide
  config matrix. Local full-suite evidence matters more here than a screenshot.
- `ocamlformat.yml`: runs on PR open/synchronize/reopened/labeled/unlabeled
  with ocamlformat 0.29.0 — same version as our pin under
  `middle_end/flambda2/.ocamlformat`.
- `claude-review.yml`: gated on
  `github.event.pull_request.head.repo.full_name == github.repository`, so
  the `claude-review` label does nothing on a fork PR. Do not rely on it.

## Evidence to carry

Owning issue + root cause in one paragraph; before/after numbers from a real
compiler run; RED with the fix reverted and GREEN with it restored; full
flambda2 suite count; format status stated honestly, including any
pre-existing failure. Body states what the change does not touch when that
bounds the blast radius.
