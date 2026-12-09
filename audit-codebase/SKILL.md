---
name: audit-codebase
description: >-
  Assess a repository or named subsystem primarily for technical-standards conformance,
  verification-system credibility (coverage, execution, repeatability, CI and merge enforcement),
  and standards-aligned maintainability. Recommend impact-first compliance fixes and standards
  decisions across any technology stack, and author or maintain repository-local standards policy
  when expressly requested without copying shared prose. Assessment is read-only by default. Not
  for general bug hunting, code changes, implementation briefs, security review, or PR correctness
  review.
---

# Audit codebase

Focus primarily on **technical-standards conformance** and **verification credibility** in one
investigation and one impact-prioritised set of recommendations. Do not turn a standards audit into
general bug hunting; retaining the current design or local standard is a valid outcome. Ordinary
repairs never need a baseline audit. Read
[select-relevant-standards.md](references/select-relevant-standards.md) directly alongside
`AGENTS.md`. The recipient's active workflow retains planning, delegation, implementation, and
delivery; this skill adds no second coordinator.

**Operations:**
- **Assessment (default, read-only):** Follow Stages 1–3 below. Do not edit target-repo code, tests,
  standards, CI, branch protection, installation links, or project records; do not install tools,
  incur external cost, or open PRs. Safe disposable probes, ordinary test-cache writes, and saving
  the assessment report artifact (`audit-report.md`) outside the target repository when supported by
  the runtime are permitted.
- **Repository-local policy authoring (only when expressly requested):** Follow
  [governance.md](references/governance.md#3-authoring-or-updating-repository-standards-policy),
  reusing adequate prior evidence and obtaining
  [explicit confirmation](references/governance.md#confirm-proposed-adoption) before recording new
  adoptions.

### Assign the assessment

For a new broad codebase, verification, or standards audit, default to one fresh assessment owner
receiving the user request, repo/revision, governing instructions, exclusions, and standards
sources; keep cross-component reconciliation with that owner. Focused assessments, delta checks,
and refreshes stay in the current context. Disclose if fresh isolation is unavailable, and apply
the profile-default rule in Stage 1 Step 3 without pausing for confirmation. Instruct the owner to
return two separate blocks—**(a) the human-readable Standards Report** and **(b) the raw Evidence
Appendix** (mechanical check logs, executed commands, passing counts, excluded non-applicable rules,
and line-range traces)—so the lead can save both to `audit-report.md` (when supported) and present
the clean report in chat without re-dumping logs or losing citations.

## 1. Establish scope and standards

1. **Bound the subject.** Use the repository, subsystem, or concern the user names. Focused reviews
   stay within their boundary and do not claim general conformance. For a **remediation or promotion
   delta** request (verifying whether a branch or diff resolves prior audit findings or meets
   [SETUP-A02](references/standards/setup.md#setup-a02) `Lightweight`-to-`Production` promotion
   obligations), scope deep checks to changed or affected components and their boundary contracts
   without re-auditing untouched subsystems (keep general PR line-by-line bug review out of scope).
2. **Map components and artifact roles.** Establish purpose, stack, execution model, revision,
   local changes, consumer entry points, and cross-component contracts from code/manifests. Separate
   **conformance subjects** from **supporting evidence** per
   [governance.md](references/governance.md#2-artifact-roles-within-selected-scope) (which governs
   evaluator/fixture exclusions and `archive` non-execution; apply existing-repo preservation per
   [Section 1](references/governance.md#1-applicability-and-scope-rules)).
3. **Separate obligations from candidates.** Read user instructions, scoped `AGENTS.md`, accepted
   requirements/ADRs, and any adopted [profile](references/profiles.md) (`Lightweight` or
   `Production`) or individual standards at their **pinned source revision** per
   [governance.md](references/governance.md#1-applicability-and-scope-rules). If neither the user
   request nor scoped `AGENTS.md` specifies a profile or individual standards, default the
   assessment lens to `Lightweight`, state that default upfront (noting `Production` can be
   requested instead), and **proceed in the same turn without pausing for user confirmation**
   (defaulting an assessment never adopts standards into `AGENTS.md`). Under a named profile
   (adopted or default), evaluate requirements **IN** that profile (treating adopted or
   user-instructed items as obligations and unadopted default items as `Proposal` rather than
   `Violation`) and do not propose requirements **OUT** of it unless a promotion trigger
   (`SETUP-A02`) applies. If an adopted source is missing or rules conflict, cite both and leave
   only dependent conclusions unassessed.
4. **Navigate and screen before deep dives.** Use the `Profiles` column and lookup table in
   [select-relevant-standards.md](references/select-relevant-standards.md) to load only matching
   files under `references/standards/` (skip `Production`-only files during a `Lightweight` audit
   unless `SETUP-A02` applies). Exclude a requirement only from source conditions or accepted scope,
   not anticipated migration cost.

| Statement | How to assess it |
|---|---|
| Required property (`DOMAIN-R01`, etc.) | Check the promised outcome; an equivalent mechanism satisfies it. |
| Package/tool choice (`PY-R01`, etc.) | Apply repository, language, purpose, production, and adoption conditions; another tool does not satisfy an explicit adopted tool requirement. |
| Triggered action (`VERIFY-A03`, etc.) | Assess task evidence when in scope; separate process findings from code defects. |
| Guidance / methods | Enforce applicability first; descriptive mechanisms are advice unless adopted by a cited requirement. |

## 2. Investigate and develop findings

Select deeper investigations by consequence, exposure, uncertainty, shared impact, and planned work
(including material obligations with no apparent tests or safeguards). On large multi-package
repositories, inventory components and run mechanical baselines breadth-first, deep-trace the
highest-consequence paths within turn limits, and record surveyed-only lower-risk subsystems in the
Evidence Appendix (and summary caveats if decision-relevant) rather than exhausting context or
claiming full coverage from a shallow pass. Distinguishing **repository-wide**,
**component-specific**, and **shared/cross-component** controls matters because a correct helper
does not prove callers use it correctly. When installed, run the read-only mechanical baselines in
[automated checkers](references/select-relevant-standards.md#automated-checkers) (Betterleaks and
`deslop-please`) before deeper investigation, falling back to manual inspection when unavailable.

Follow selected consumer workflows through callers, implementation, config, state changes, CI, and
retained results across in-scope lenses (not separate reviews):
- **Standards conformance:** Trace each in-scope requirement from `AGENTS.md` or the assessed profile
  through actual callers, boundaries, config, state changes, CI, and retained results to verify
  whether the promised outcome is upheld (checking bypasses, invalid inputs, boundaries,
  failure/recovery, timeouts/limits, and concurrency where required by in-scope standards). **Do
  not actively hunt for unrelated bugs outside in-scope standards**; only note an incidental
  correctness, security, or durability bug if stumbled upon while checking standards.
- **Verification credibility & enforcement:** Trace important outcomes across six concerns (also
  use directly for focused verification audits, loading
  [verification.md](references/standards/verification.md)):

| Concern | What to establish |
|---|---|
| **Protection** | Which important behaviours, failure paths, boundaries, and cross-component contracts have credible evidence vs. remain unsupported? |
| **Credibility** | Does each check prove its claim with independent expected results and meaningful assertions? What do mocks, static checks, or metadata leave unproved? |
| **Execution** | Are intended checks collected and selected, or do wrappers, retries, exclusions, skips, or swallowed failures hide gaps? |
| **Repeatability** | Can another person or agent run the checks from documented prerequisites with controlled inputs and interpretable results? |
| **Enforcement** | Do local commands, CI selection, and required merge gates cover affected changes/consumers and block on failure? (A workflow file does not prove remote branch protection.) |
| **Maintenance** | Which brittle, redundant, or slow checks impede feedback, and what distinct protection must survive consolidation? |

- **Maintainability (when in scope):** Apply the architectural maintainability checks below when
  `DESIGN` or `SETUP-R10` is in scope, or when the user explicitly requests a maintainability or
  refactoring assessment (`Lightweight`-only `PY` and `REACT` scopes stay limited to their adopted
  complexity and typing checks: `PY-R04` `C901`, `PY-R05` `mypy`, `REACT-R02` `tsc`): spot
  scattered domain rules, callers reconstructing ordering/recovery, useless shallow indirection, dead
  exports or orphan helpers, unjustified branching complexity, optional-field or boolean-flag bags
  where discriminated unions belong, field leaks, module cycles/tangles, oversized files or wide
  sibling sprawl, mocks hiding composition bugs, and brittle tests, tied to concrete caller or
  maintenance burden (consolidate shallow wrappers without creating god-files; decline any lint
  whose noise outweighs protection; do not build formal models for imagined paths).

**Focused companion methods (optional, proportional).** Trace unfamiliar execution flows and
downstream caller impact directly from entrypoints and state changes, exercise real behaviour
within read-only bounds, delegate detailed test coverage, assertion strength, or pruning audits
across any language to [audit-tests](../audit-tests/SKILL.md) when available, review READMEs and
operational documentation against [documentation.md](references/standards/documentation.md), review
skills read-only against [skill-review.md](references/skill-review.md), and apply bundled
[design.md](references/standards/design.md) or
[test consolidation](references/standards/verification.md#replace-tests-after-consolidation)
methods.

**Safe bounded execution:** Inspect imports, subprocess targets, discovery, and symlinks before
running any check (never execute prohibited archived code; report blocked gates unverified and
continue independent permitted checks without rewriting required commands). Run the cheapest
relevant check (plus a valid control for suspected bypasses where feasible); do not run every suite
just to inflate pass counts.

**Classify findings cleanly** (group one root cause into one finding, distinguish compliance gaps from
missing evidence or unclear intent, and preserve artifact-role exclusions per
[governance.md](references/governance.md#2-artifact-roles-within-selected-scope)):

- **Finding type:** `Violation` (evidence establishes an applicable adopted or instructed obligation
  is unmet, including code bugs that violate it), `Verification gap` (evidence does not prove an
  in-scope claim or contract is ambiguous; name who can settle it), `Proposal` (unadopted
  target-profile gap, optional upgrade, or adoption candidate beyond current obligations), or
  `Defect` (only an incidental high- or medium-impact correctness, security, or durability bug
  stumbled upon outside in-scope standards; do not actively hunt for these).
- **Impact:** Judge real-world **Impact** (`High`, `Medium`, or `Low`) from concrete failure
  consequence and realistic trigger/likelihood in this codebase (such as data loss, silent missed
  gate, leaked secrets, or recurring maintenance drag), with qualitative effort noted second as
  ROI context. Always rank items by Impact/Risk first, never by easiest effort.
- **Status:** `Enforced` vs. `Unenforced / Unverified` (distinguish declared policy from executed,
  blocking protection).

State the assessed repository/revision and pinned standards source revision **once** in the report
scope header (citing a different revision inline only when an item comes from another source). Tag
each standards item with its owning file and compact stable ID (`SETUP-R04`, `DATA-R13`), keeping
full line-range traces and executed command output in the Evidence Appendix.

## 3. Recommend and report

Recommend compliance repair, verification, clarification, adoption, retention, or deferral at
**decision depth** (do not write implementation designs, file inventories, or migration plans unless
requested). Prioritise high-impact compliance gaps over low-impact cosmetic wins. Never disguise
obvious single-path fixes as decisions, and never compress decisions or findings into cryptic
shorthand labels that strip away what breaks or why a trade-off exists.

### Report the assessment

Write concisely in clear, concrete prose while preserving exact IDs and limits. Separate the
operator's readable standards report from raw audit evidence:

- **Two-tier output (`audit-report.md` + clean chat report):** When the host runtime supports
  persistent conversation artifacts outside the target repository, save the **complete
  human-readable report plus a separate Evidence Appendix** (executed mechanical checks, passing
  test counts, CI run IDs, excluded non-applicable standards with reasons, line-range traces,
  constraints/behaviour to retain, and full `AGENTS.md` adoption records) to `audit-report.md` and
  link it at the top of the opening section. In plain CLI or runtimes without conversation
  artifacts, write no repository files; present the clean report directly in chat and provide the
  Evidence Appendix on request.
- **No mechanical noise in chat:** Do not fill the opening with passing-check inventories or excluded
  rule IDs, do not repeat 40-character commit SHAs or mid-sentence URLs inside item prose, do not add
  a redundant 1-line summary table before the real items, and do not duplicate all items again at
  the bottom. Omit empty sections cleanly.

Present the chat report in this impact-first structure:

1. **Compliance status (2 to 3 lines):** Name the assessed repository/revision, profile and pinned
   standards source revision (**once**), link to `audit-report.md` (when saved), which adopted
   standards areas are compliant and enforced, and how many compliance items or decisions follow.
2. **Standards non-compliance and enforcement gaps (sorted highest Impact first):** Unmet or
   unenforced in-scope standards (`Violation`, `Verification gap`, and conformance gaps against an
   explicitly assessed target profile—distinguishing active obligations from unadopted target
   rules; never mix out-of-standards `Defect` bugs here). Give each item a short ID (`C1`, `C2`,
   ...) and `Impact · Effort` cue (marking `Unenforced` or `Unverified` when declared policy differs
   from execution) with three plain-English beats:
   - **Today:** How the repository actually behaves in plain English (no unexplained flag or rule-ID
     jargon).
   - **Impact:** Concrete failure mode and realistic trigger/likelihood in this codebase.
   - **Compliance fix:** Plain description of what bringing it into compliance changes, ending with
     one quiet tag (`[file](...) · AREA-R##`).
3. **Standards decisions needing a call (sorted highest Impact first):** Genuine policy, profile or
   rule adoption, transition resolution, relaxing-vs-pinning, or CI-gate scope trade-offs (omit if
   none). Give each a short ID (`D1`, `D2`, ...) plus quiet impact framing calibrated to actual
   exposure, and four decision-ready parts:
   - **Situation:** Plain-English current state and why a decision is needed.
   - **Impact & trade-off:** Concrete risk of skipping or relaxing vs. ongoing maintenance,
     friction, or complexity cost of enforcing.
   - **Options table:** `Option | What changes | Risk / impact reduced | Ongoing cost / risk`
     (2 to 3 concrete options, marking **(Recommended)** first). For standards-adoption options, keep
     [explicit confirmation details](references/governance.md#confirm-proposed-adoption) (profile
     or IDs, pinned source revision, scope, exceptions, unresolved gaps) directly under that option,
     with full `AGENTS.md` text in `audit-report.md` (when saved, or on request in plain CLI).
   - **Why recommended:** Short rationale for this repository today and what condition would flip the
     call later.
4. **Optional standards hardening (sorted highest Impact first, omit when empty):** Deferrable
   `Proposal` upgrades beyond adopted obligations using the same self-explanatory `Today / Impact /
   Change` beats (if more than ~4 minor items exist, keep the highest-impact ones in chat and place
   minor polish in `audit-report.md` when saved, or provide it on request in plain CLI).
5. **Also noticed — incidental bugs outside standards (secondary, omit when empty):** Only high- or
   medium-impact `Defect` bugs stumbled upon while checking standards, using `Today / Impact / Fix`
   in this clearly separated section so they never hijack technical-standards compliance.
6. **Caveats (2 to 4 short bullets, omit when none):** Only unverified limits or skipped checks that
   could change a decision (full unverified inventory belongs in `audit-report.md` when saved, or
   on request in plain CLI).
7. **Closing prompt (1 line):** Ask which item IDs and decision options the user wants to act on,
   keeping unconfirmed adoption options as proposals per
   [explicit confirmation](references/governance.md#confirm-proposed-adoption).

When selected findings move forward, hand intended improvements, sources, constraints to retain,
evidence limits, unsettled business or architectural decisions, and unresolved dependencies to the
recipient's active workflow and responsible owner without starting implementation or creating a second
tracker.
