# software-mansion/starknet-jvm — PR conventions (mined 2026-11-26)

Evidence: 30 most recently merged PRs sampled (`gh api repos/software-mansion/starknet-jvm/pulls?state=closed`);
five threads read verbatim: #658, #654, #656, #645, #649.

- Title: short imperative, often conventional prefix (`ci:`, `fix:`), no issue number in the title.
- Body: own template with `## Describe your changes`, `## Verification`, `## Linked issues`
  (`Closes #N`), `## Breaking changes` checkbox. CI-only PRs use a short body, eg #654.
- BEFORE / FIX / AFTER structure is common on changes authored by our account (#658, #1755 analogue).
- Merge: squash, by maintainers `snickerdoodle2` or `franciszekjob`; reviews are plain APPROVED
  with occasional inline nits (#649) or multi-round precision demands (#645).
- `.github/workflows/actions.lock` is enforced by `verify-lockfile.yml` — any new `uses:`
  requires `gh actions-lock` and `gh actions-lock --no-fix` ("All N workflows valid").
- No CLA and no binding AI rule; disclosure line in the PR body is customary.
- CI-only changes merge: #654 (PR check), #649 (publish gating), #653 (actions lock) all landed.

Re-mine after 2026-11-10 or when a review contradicts this note.
