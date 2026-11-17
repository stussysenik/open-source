# Staff-engineer judgment & OSS contribution — canonical materials vs the playbook

Dated 2026-11-17. Gap analysis is against the 11 sections of `docs/oss-playbook.md`.
Every external claim carries a URL (S# → `## Sources`). All listed pages were fetched
on 2026-11-17 unless marked UNVERIFIED. UNVERIFIED items are not recalled from memory.

## 1. Canonical materials (title — author/org — URL — what it teaches)

Staff engineering / review culture
1. *Staff Engineer* (book) — Will Larson — staffeng.com/book [S1].
   The Staff+ map: slow feedback cycles replace the coding REPL; authority is loaned, not owned.
   The interview-grounded blueprint for the role; read it as the operating manual for every thesis in Larson's guides.
2. Staff archetypes — Will Larson — staffeng.com/guides/staff-archetypes/ [S2].
   Four archetypes — Tech Lead, Architect, Solver, Right Hand. "The Solver digs deep into arbitrarily complex problems and finds an appropriate path forward."
   Every Staff+ engineer clusters into one; career ladders paper over the difference.
3. Work on what matters — Will Larson — staffeng.com/guides/work-on-what-matters/ [S3].
   Avoid snacking (easy, low-impact), preening (visible, hollow), chasing ghosts (wrong-problem heroics).
   "Work where there's room *and* attention" — and do the small edit that unblocks a project, not the new build.
4. Manage technical quality — Will Larson — staffeng.com/guides/manage-technical-quality/ [S4].
   Escalation ladder: fix hot spots → adopt best practices → leverage points; "pick the cheapest, most straightforward tool likely to work."
   Debt is the expected normal state of successful companies; ground quality work in leverage points (interfaces, state, data models).
5. Staying aligned with authority — Will Larson — staffeng.com/guides/staying-aligned-with-authority/ [S5].
   Staff+ authority is proxied and retractable; "Never surprise your manager"; feed them context without making them solve it.
   The discipline of advocating your vision without getting kicked out of the room.
6. To lead, you have to follow — Will Larson — staffeng.com/guides/to-lead-follow/ [S6].
   "The most effective leaders spend more time following than they do leading."
   Give support quickly to trustworthy leaders, even on approaches you'd not have picked; make feedback explicitly non-blocking.
7. Operating at Staff — Will Larson — staffeng.com/guides/operating-at-staff/ [S7].
   The Topics keystone list — write strategy, curate technical quality, stay aligned with authority, to lead you have to follow,
   learn to never be wrong, create space for others, build a network of peers. Defers the glue-work treatment to Tanya Reilly explicitly.
8. Being Glue — Tanya Reilly — noidea.dog/glue [S8].
   Glue work = the work that makes a team succeed; signal for technical leadership, but non-promotable if allocated accidentally.
   Manage it deliberately: make impact visible, frame it usefully, share the cost, keep levelling your core skill deliberately.
9. The Staff Engineer's Path — Tanya Reilly — noidea.dog/staff [S9].
   Three parts — big-picture thinking, project execution, levelling up; part three = direct and indirect influence
   (mentorship, coaching, sponsorship, delegation, great code and design reviews). A Staff+ is a force multiplier, not a soloist.

OSS conduct / process
10. How to Contribute to Open Source — GitHub — opensource.guide/how-to-contribute/ [S10].
    Anatomy of projects (author/owner/maintainer/contributor/community member); "Do your homework beforehand."
    ~28% of casual contributions are documentation; one polite bump after ~a week; "Respect community decisions" — maintainers
    have to live with them longer; "Review AI-assisted contributions carefully… Contributors remain responsible for the changes they submit."
11. Building Welcoming Communities — GitHub — opensource.guide/building-community/ [S11].
    The contributor funnel (user → contributor → maintainer); a Mozilla study (re-reported here) found contributors who got
    a review within 48 hours had a much higher rate of return; "consensus seeking" beats voting; share ownership, zero-tolerance for bad actors.
12. Contributing to open source (quickstart) — GitHub Docs — [S12].
    Community Standards checklist (README, CoC, CONTRIBUTING, LICENSE, Security policy) is the first contact; start with minor docs or
    `help wanted`/`good first issue`; unlabeled work → ask in the issue first; **"Avoid force pushing once a pull request has been submitted"**;
    keeping the existing PR open preserves maintainer context; weeks-unaddressed → polite bump, don't @-mention the maintainer.
13. The Standard of Code Review — Google eng-practices — [S13].
    "It is the duty of the reviewer to make sure that each CL is of such a quality that the overall code health of their codebase
    is not decreasing as time goes on." Rule: "favor approving a CL once it is in a state where it definitely improves the overall
    code health… even if the CL isn't perfect." Nit: prefix; style guide absolute authority; escalate to leads/maintainers;
    technical facts overrule personal preference.
14. What to look for in a code review — Google eng-practices — [S14].
    The reviewer checklist: design, functionality, complexity, tests, naming, comments (explain *why*, not *what*), style, documentation.
    "A particular type of complexity is over-engineering… solve the problem they know needs to be solved *now*"; review every line;
    compliment good things; "Nit:" for non-blocking polish.
15. A guide to the Kernel Development Process — Linux kernel docs — [S15, S16].
    (Reviewprocess.rst content lives here → `6.Followthrough.html`: reviewers get grumpy, code review is about the code, not you.)
    "One fatal mistake is to ignore review comments in the hope that they will go away"; add a patch changelog on resubmit;
    appeals go up the chain (Morton), not sideways; regressions after merge must be fixed or the patch gets pulled.
16. Submitting patches — Linux kernel docs — [S17].
    "Solve only one problem per patch"; separate logical changes; imperative mood; self-contained description (don't make reviewers
    reconstruct the thread); `Signed-off-by` DCO chain; checkpatch.pl and get_maintainer.pl; wait ≥1 week before pinging
    (2–3 weeks typical); RESEND only for unmodified patches; "Linus Torvalds is the final arbiter of all changes accepted into the Linux kernel."
17. Kernel Guidelines for Tool-Generated Content — Linux kernel docs — [S18].
    Disclose tools, inputs, prompts, and affected portions; "If in doubt, choose transparency."
    "Expect additional scrutiny in proportion to how much of it was generated"; "You are expected to understand and to be able to
    defend everything you submit. If you are unable to do so, then do not submit the resulting changes."
18. AI Coding Assistants — Linux kernel docs — [S19].
    "AI agents MUST NOT add Signed-off-by tags. Only humans can legally certify the Developer Certificate of Origin."
    Reproducer required for non-trivial bugs; write the fix in the same session while context is hot; build + checkpatch clean;
    "Indicate what could not be done." AI tools never send anything themselves.
19. Strict No LLM / No AI Policy — Zig Code of Conduct — [S20].
    "No LLM-generated content, whether it be code or prose. No LLMs for editing, including fixing spelling or grammatical errors.
    No LLMs for translation… brainstorming… finding bugs." A blanket, easily enforceable rule — the cleanest institutional stance.
20. Contributor Poker and Zig's AI Ban — Loris Cro, ZSF VP Community — [S21].
    "In contributor poker, you bet on the contributor, not on the contents of their first PR."
    Zig invests reviewer time up front in *people*; LLM output maximizes apparent PR quality while minimizing contributor growth —
    AI contributions arrive as "worthless drive-by PRs full of hallucinations… to insane 10 thousand line long first time PRs."
21. The Zig project's rationale — Simon Willison — [S22].
    Second-order coverage of the same primary material; notes Bun (now Anthropic-owned) declined to upstream its 4x build-speed work
    because of the ban. Use for date/provenance context; do not cite as the primary source when S20/S21 suffice.
22. Drowning in AI slop — cURL ends bug bounties — The New Stack (Stenberg interview) — [S23].
    cURL shut its $10k HackerOne bounty at the end of January 2026. May 2025: "We now ban every reporter INSTANTLY who submits
    reports we deem AI slop… We are effectively being DDoSed." January 2026: "We need to do something to prevent us from drowning."
    Legitimate AI-assisted reports still welcome if verified (e.g. Joshua Rogers' tool-found list).
23. Writing your first contribution for Django — Django docs — [S24].
    The mature onboarding path: fork, editable install, baseline suite twice, write the failing test first ("a regression test
    should fail while the bug still exists"), full suite, docs + release notes in the same change.
24. Contributing code — Django docs — [S25].
    Curated "easy pickings" ticket pool; claim the ticket in the tracker before coding; reviewing others' PRs is a contribution;
    explicit feature-request gate before implementation.

UNVERIFIED / not found:
- `reviewprocess.rst` — 404 at `docs.kernel.org/process/reviewprocess.html`; its content lives in *A guide to the Kernel
  Development Process* → `6.Followthrough.html` [S15, S16].
- Google `reviewer-checklist.html` — 404; the reviewer checklist lives in [S13]/[S14].
- staffeng.com essay "hegemony vs architecture" — web search 2026-11-17 found no such staffeng.com piece. Closest fetched analogues
  for "operating in an existing mature codebase": [S4] (hot spots over programs), [S5] (proxied authority), [S6] (follow), [S7].
  Larson also writes on lethain.com — not fetched (out of scope).
- The Mozilla 48-hour review finding is re-reported by [S11]; its primary deck URL is not re-verified here.

## 2. Gap analysis vs `docs/oss-playbook.md`

Δ = recommended one-line delta for the playbook. "covered" = canonicals add nothing beyond what we have.

| § | What canonical materials add | Gap | Δ (one line) |
|---|---|---|---|
| 1 Why this exists | Zig: maintainer's bet is on the contributor, not the diff (S21); Google: approve what improves code health even if imperfect (S13). | missing | Frame the bet as iterated: optimize for the maintainer betting on *our next* PR, not this one. |
| 2 The gate | opensource.guide: anatomy of projects + "do your homework" watch phase (S10); GitHub Docs: Community Standards checklist (S12). | missing (minor) | Add watch-before-work + the Community Standards checklist to the first-contact mine. |
| 3 First hour | opensource.guide role anatomy + gaearon "read every issue and PR" of one project (S10); GitHub Docs ask-first rule for unlabeled issues (S12). | minor | Add `/contribute`-style first move: labeled `good first issue` or ask in-issue before coding. |
| 4 Making the change | Kernel: one logical change per patch, imperative mood, self-contained description (S17); Google: over-engineering is the failure mode to resist (S14); Django/GitHub: docs + changelog in the same patch (S24, S12). | missing (docs) | Add: docs + a self-contained PR description ship in the patch; never make the reviewer reconstruct history. |
| 5 Verification ladder | Kernel: reproducer or the report gets ignored; "say so explicitly" if untested; build + checkpatch clean (S19); Google: tests must fail when code breaks; false-positive vigilance (S14). | partial | Add: make the repro *trivial for the maintainer* — base commit + exact command + expected output. |
| 6 Code quality floor | Google: comments explain *why*; compliment good things (S14); Kernel (Morton, via S15): every review comment without a code change becomes a code comment. | missing | Add: comments carry *why*; a question answered = a comment added; name good things in the reply. |
| 7 Repo classes | Zig strict No-LLM CoC — contributions inadmissible (S20); kernel tool-generated policy — disclose tools/prompts; scrutiny ∝ generated share (S18); Django claim-then-patch, easy-pickings (S24, S25). | missing (LLM-policy class) | Add a table row: **LLM-policy repos (Zig, kernel)** — AI contribution = disclose or don't submit; expect outright rejection. |
| 8 Reviewer feedback loop | GitHub Docs: no force-push after submit, keep the *same* PR, weeks-unaddressed → one polite bump, don't @-mention (S12); opensource.guide: "be responsive… walking away is bad form" (S10); Kernel: grumpy ≠ personal, ignoring = fatal, escalate up not sideways (S15, S16); face-to-face, then record the result (S13). | missing (minor) | Add: never force-push after review starts; never reopen a new PR for amendments; reviewer silent >1 week → one bump, not an @-mention. |
| 9 Self-learning loop | Kernel docs as canon of record; Google mentoring function of review (S13); contributor poker reframes OBSERVE: mine *who* gets re-merged (S21). | contradicts (small) | Blunt the adversarial-only tone: the mine also credits re-invited contributors — a durable bet, not one diff. |
| 10 Time budgets | GitHub Docs / opensource.guide / kernel all land on ~1–2 weeks of patience, one polite bump, then walk (S10, S12, S17). Our ≤3-day is a stop-loss, not an expectation on the repo. | contradicts (framing) | Reframe ≤3-day explicitly as *our* stop-loss; add bump cadence: ≥1 week → one bump → keep or pick another target. |
| 11 Anti-patterns | Kernel: undefended AI series → rejection without detailed review (S18); unverified reports = ignored (S19); curl: AI slop = "effectively… DDoSed", bounty closed (S23); Zig: hallucinated 10k-line PRs (S21); Google: over-engineering (S14). | missing (the 2026 failure mode) | Add anti-pattern: **undefended AI output** — if you can't explain and defend the diff line-by-line, don't submit it. |

### Cross-cutting findings

- Three independent institutions (kernel, Zig, opensource.guide) converge on one rule: tool-assistance is allowed only with disclosure, ownership, and a human who can defend the result (S10, S18, S19, S20). The playbook enforces the human-responsibility half but names no disclosure norm.
- Maintainers have an explicit, documented entitlement to reject undefended or unverified submissions *without detailed review* (kernel, S18) and active bans on reporters (curl, S23) — the playbook's "refusal beats false green" is the same instinct pointed at ourselves.
- The "reviewer's budget" principle we cite internally has a canonical twin: Linux
  maintainers exist so Linus doesn't have to; Google splits every-line review across reviewers (S14).
  Our "~10 minutes of reviewer time" rule scales that principle correctly.
- Contributor poker (S21) supplies the missing positive framing: the playbook enforces cost-minimization for
  the maintainer; Zig additionally bets on the contributor. Neither replaces the other — but the playbook
  can state that our goal is to *earn re-merge*, not just to merge once.
- Google's "approve anything that definitely improves code health, even if not perfect" (S13) and kernel's
  "regressions that you can't fix get your patch pulled" (S16) are the two ends of the same quality bar —
  the playbook currently encodes only the "don't make it worse" end, which is the correct end.

## 3. What we already do right (audit both directions)

- RED-first repro matches Django's documented tutorial verbatim: write the failing test, verify it fails, then the code, then the full suite (S24) — and the kernel's "reproducer required for non-trivial bugs" (S19).
- One concern / smallest complete diff is the kernel's "one logical change per patch" (S17) aimed at the Google failure mode — "solve the problem they know needs to be solved now" (S14). Our SRP rule is stricter, not weaker.
- Mine-the-merged-PRs is a superset of canonical newcomer guidance: opensource.guide's "do your homework" (S10) and GitHub Docs' Community Standards checklist (S12) point at the same doors; the playbook institutionalizes them with a 14-day re-mine.
- Reply-day-of, receipts-not-apology, keep-the-same-PR, Allow-edits-from-maintainers matches GitHub Docs' "respond promptly, don't open a new PR, avoid force pushing" (S12) and kernel followthrough (S16) — we exceed the baseline.
- "Refusal beats false green" and named-unverified status are the kernel's "say so explicitly: maintainers currently waste too much time analyzing unverified reports and untested fixes" (S19) applied as a gate — honest evidence L6 is canonical epistemics enforced structurally.

## 4. Sources (exact URLs)

S1  https://staffeng.com/book
S2  https://staffeng.com/guides/staff-archetypes/
S3  https://staffeng.com/guides/work-on-what-matters/
S4  https://staffeng.com/guides/manage-technical-quality/
S5  https://staffeng.com/guides/staying-aligned-with-authority/
S6  https://staffeng.com/guides/to-lead-follow/
S7  https://staffeng.com/guides/operating-at-staff/
S8  https://noidea.dog/glue
S9  https://noidea.dog/staff
S10 https://opensource.guide/how-to-contribute/
S11 https://opensource.guide/building-community/
S12 https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source
S13 https://google.github.io/eng-practices/review/reviewer/standard.html
S14 https://google.github.io/eng-practices/review/reviewer/looking-for.html
S15 https://docs.kernel.org/process/development-process.html
S16 https://docs.kernel.org/process/6.Followthrough.html
S17 https://docs.kernel.org/process/submitting-patches.html
S18 https://docs.kernel.org/process/generated-content.html
S19 https://docs.kernel.org/process/coding-assistants.html
S20 https://ziglang.org/code-of-conduct
S21 https://kristoff.it/blog/contributor-poker-and-ai/
S22 https://simonwillison.net/2026/Apr/30/zig-anti-ai/
S23 https://thenewstack.io/drowning-in-ai-slop-reports-curl-ends-bug-bounties/
S24 https://docs.djangoproject.com/en/stable/intro/contributing/
S25 https://docs.djangoproject.com/en/stable/internals/contributing/writing-code/
