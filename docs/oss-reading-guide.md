# OSS literature review — human packet

Role: human reading guide. The agent-facing distillations live in
`docs/oss-playbook.md` (doctrine) and `docs/<repo>-conventions.md` (instances).
You are reading this to build the taste, not the rules — the rules exist
already; the judgment doesn't transfer without the reading. Once you've done
the core path, `docs/reviewer-think-first.md` is the per-repo companion:
what each maintainer does first, which failures reached them preventable,
and the pre-review checklist that is "we're helping always" made mechanical.

Ordered for a human pass. ~45 min for the core path; ~3h for the full pass.
Every URL below was fetched on 2026-11-17 (see
`docs/research/2026-11-17-staff-eng-oss-materials.md` for the gap analysis
that turned this into playbook deltas). Time estimates are mine, approximate.

## Core path — read these three first (~40 min)

1. **Submitting patches — Linux kernel docs** — https://docs.kernel.org/process/submitting-patches.html (~15 min)
   Why first: this is the origin text of almost every rule our playbook cites —
   small patches, one logical change, self-contained descriptions, and the
   maintainer as sole arbiter. Notice *why* each rule exists: it protects the
   reviewer's context-switch cost, not the author's convenience.
   Playbook §2/§4/§8.
2. **Being Glue — Tanya Reilly** — https://noidea.dog/glue (~15 min)
   Why: the canonical account of the invisible labor our process runs on —
   making other people's work land. Notice the failure mode: glue work that
   is unrecognized and unreciprocated. This is what reviewer-think-first is,
   named honestly. Playbook §1/§8.
3. **Contributor Poker and Zig's AI Ban — Loris Cro** — https://kristoff.it/blog/contributor-poker-and-ai/ (~10 min)
   Why: the clearest statement of what a maintainer is actually betting on.
   Every gate in our system is a variant of "will this person come back and
   be worth it again?" Playbook §1/§9.

## Staff-engineer operating manuals (Will Larson, ~45 min total)

4. **Work on what matters** — https://staffeng.com/guides/work-on-what-matters/ (~8 min)
   Snacking / preening / chasing ghosts. Read "Preening" slowly — every
   AI-slop PR is preening with extra steps. Playbook §1.
5. **Staff archetypes** — https://staffeng.com/guides/staff-archetypes/ (~5 min)
   Tech Lead / Architect / Solver / Right Hand. Our fork work is Solver:
   deep-dive one problem, land, move on. Name your current archetype per PR.
6. **Managing technical quality** — https://staffeng.com/guides/manage-technical-quality/ (~8 min)
   Hot spots over programs; "cheapest tool that will work." This is the
   doctrine behind "smallest complete diff." Playbook §4.
7. **Staying aligned with authority** — https://staffeng.com/guides/staying-aligned-with-authority/ (~8 min)
   "Never surprise your manager" — applied to maintainers: never surprise the
   reviewer. The inline reply with receipts is this rule made mechanical.
8. **To lead, you have to follow** — https://staffeng.com/guides/to-lead-follow/ (~5 min)
   The most effective leaders follow more than they lead. The OSS form:
   maintainers gave you the review; your job is to execute it, not grade it.
9. **Operating at Staff** — https://staffeng.com/guides/operating-at-staff/ (~8 min)
   The topic keystone. Use it as the checklist for what "staff behavior in an
   external repo" means — influence, not execution volume.
10. **The Staff Engineer's Path** — https://noidea.dog/staff (~skim; book)
    Three parts: big-picture thinking, project execution, levelling up
    (mentorship, coaching, delegation, reviews as force multiplication).

## Review culture (Google + kernel, ~35 min)

11. **The Standard of Code Review** — https://google.github.io/eng-practices/review/reviewer/standard.html (~10 min)
    "Approve once it definitely improves code health, even if not perfect."
    The lower bound our playbook codes as "don't make it worse."
12. **What to look for in a code review** — https://google.github.io/eng-practices/review/reviewer/looking-for.html (~10 min)
    Design, functionality, complexity, tests, naming, comments, style,
    documentation. Note what it *doesn't* say: enthusiasm. Reviews are
    defect-oriented — which is why our author voice is mechanical.
13. **A guide to the Kernel Development Process** — https://docs.kernel.org/process/development-process.html (~15 min)
    Read Part 6 "Followthrough" (reviewers get grumpy; ignoring comments is
    fatal) and the Morton escalation rule: fix it, or reply, never vanish.

## OSS mechanics (opensource.guide + GitHub docs + Django, ~40 min)

14. **How to Contribute to Open Source** — https://opensource.guide/how-to-contribute/ (~12 min)
    Anatomy of a project (owner/maintainer/contributor), "do your homework,"
    one polite bump after ~a week, "contributors remain responsible for the
    changes they submit" — the AI-responsibility clause that predates the
    LLM debate. Playbook §2/§8.
15. **Building Welcoming Communities** — https://opensource.guide/building-community/ (~12 min)
    The funnel user → contributor → maintainer; a Mozilla study found
    contributors whose PR got a review within 48h returned at much higher
    rates. Why maintainer latency is a *repo health* metric, and why our
    patience norm is 1–2 weeks, not 3 days. Playbook §10.
16. **GitHub Docs — Contributing to open source** — https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source (~8 min)
    Community Standards checklist; ask-in-issue before starting unlabeled
    work; **"avoid force pushing once a pull request has been submitted."**
    Playbook §8.
17. **Django — Writing your first contribution** — https://docs.djangoproject.com/en/stable/intro/contributing/ (~8 min)
    The tutorial our TDD habit matches verbatim: failing test → fix → full
    suite → docs in the same change. The template for onboarding a repo
    *by reading its docs until they read like this*.
18. **Django — Writing code (contribution checklist)** — https://docs.djangoproject.com/en/stable/internals/contributing/writing-code/ (~8 min)
    Claim the ticket before coding; easy-pickings pools exist to be drained;
    reviewing others' PRs is itself a contribution. Playbook §2/§3.

## LLM-era norms (kernel + Zig + curl, ~30 min) — the 2026 layer

19. **Kernel — AI coding assistants** — https://docs.kernel.org/process/coding-assistants.html (~10 min)
    AI agents must **not** add Signed-off-by; only humans certify the DCO.
    Reproducer required; write the fix in the same session; "Indicate what
    could not be done." Playbook §6/§11.
20. **Kernel — Generated content guidelines** — https://docs.kernel.org/process/generated-content.html (~8 min)
    Disclose tools, inputs, prompts, affected portions. "If in doubt, choose
    transparency." Scrutiny ∝ generated share; you must be able to defend
    every line or don't submit. Playbook §7 (LLM-policy class)/§11.
21. **Zig — Strict No LLM policy** — https://ziglang.org/code-of-conduct (~5 min)
    The cleanest enforceable stance in the ecosystem. Read the wording once;
    remember it exists so you recognize it on sight. Playbook §7/§11.
22. **Drowning in AI slop — cURL ends bug bounties** — https://thenewstack.io/drowning-in-ai-slop-reports-curl-ends-bug-bounties/ (~7 min)
    Stenberg, May 2025 / January 2026: instant bans on slop, bounty closed,
    "effectively being DDoSed." The reason every gate we have is phrased as
    *your* cost to the maintainer, not the maintainer's generosity.
23. **The Zig project's rationale — Simon Willison** — https://simonwillison.net/2026/Apr/30/zig-anti-ai/ (~5 min)
    Second-order coverage with date/provenance context; useful for the Bun
    upstream story. S20/S21 stand alone as primary sources.

## What the numbers never said — the causal layer per repo

Numbers were navigation. This is the understanding the mine should have
surfaced — each claim traces to the raw report cited, or is labeled inference
(ours, unverified).

**argent — measurement-first review culture.** Why: native-tooling claims
cannot be verified by reading code; the only truth is a booted device or a
real container next to yours. hubgan's Pixel-7 byte counts, latekvo's Vega
VVD eval repro, filip131311's live argv reads are not pedantry — they are the
cheapest reliable signal this repo has. Empty-body approvals mean "small
claim, obviously correct, verified by compile + CI"; the long waits on native
PRs (48d, 19.6d) mean maintainer attention is the binding constraint and the
process prices it accordingly: it accepts anything cheap to check that keeps
the wire honest. *Evidence: docs/research/2026-11-17-argent-merged-prs-raw.md;
our #2001 was the same lesson from the author's chair.*

**open-design — merging is batched behind manual QA.** Why: every user-visible
change needs a human on macOS/Windows to certify it, and QA happens in
batches. The process therefore optimizes *review cost* ruthlessly (template
discipline, red→green proofs, premise checks by the Looper reviewers) and
accepts *latency* as a fixed constant (18d median). ~One blocking edge per PR
is the adversarial review budget, not incompetence: reviewers look for the
single structural failure, not style. *Evidence:
docs/research/2026-11-17-open-design-merged-prs-raw.md; QA bottleneck ≠
reviewer; merge parties.*

**Paradev — trust pipeline = CI + CLA + maintainer-edits.** Why: 2500 merges
in 120 days with 6 human approvals total means the repo runs on mechanical
avatars of judgment — Biome, snapshot guards, CLA Assistant — because no
human can eyeball that volume. Squash-merge because history is a changelog.
CI red is not advisory; it is the only review most PRs get. Pushback with
reasoning is accepted because it costs the reviewer one read, not a
re-litigation. *Evidence: docs/research/2026-11-17-paradev-merged-prs-raw.md.*

**TypeGPU — one maintainer's taste is the law of the land.** Why: iwoplaza
decides architecture (throw vs convert), sometimes overrides another
maintainer's blocking review, and merges with an occasional "Looks good!"
Zero human approvals in #3265 is not process collapse — it is a maintainer
who knows the diff, spending a 30-second yes. Median 3 days hides a long
tail that is attention scheduling, not opposition. *Evidence:
docs/research/2026-11-17-typegpu-merged-prs-raw.md.*

**storybook — scale forces process to replace judgment.** Why: 1000 merged
PRs in 120 days means maintainer judgment is scarce and systematically
allocated: Danger (lint for process), the three-stage bot (machine review
with human-message provenance), qa labels (manual QA is opt-out for
non-functional diffs), merge commits (this repo's release tooling keys off
per-PR provenance), and `review:verified` as the maintainer's stamp at merge.
Red Danger bypassed 9/30 times by maintainer discretion because the labels
are not author-settable — the gate is social, not mechanical. *Evidence:
docs/research/2026-11-17-storybook-merged-prs-raw.md.*

**The cross-repo pattern.** Every gate observed traces to one cause:
maintainer attention is the scarcest resource in OSS, so every process —
templates, labels, bots, checklists, quirks like squash vs merge commits —
is a machine for deciding *which* diffs deserve a human's ten minutes.
Contributing well means pricing your own diff against that machine before
the machine prices it for you.

## For the owner

The intent: after the core path you should feel the rules change shape from
"checklists" to "economics of attention" — that is the staff-level read, and
it is the one that predicts what a maintainer will flag before they flag it.
If any section contradicts what you see in a live review, the live review
wins; note it on the PR and in the per-repo conventions doc.
