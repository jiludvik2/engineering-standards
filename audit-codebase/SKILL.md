---
name: audit-codebase
description: >-
  Assess a repository or named subsystem for technical-standards gaps, verification-system
  credibility (coverage, execution, repeatability, CI and merge enforcement), and concrete
  improvements to structure, interfaces, and tests. Recommend prioritised repairs, adoption
  decisions, and simplifications across any technology stack. Use for a standards audit,
  verification assessment, codebase improvement assessment, or bounded architecture/refactoring
  assessment. Also author or maintain repository-local standards policy when expressly requested,
  recording selected shared requirements without copying their prose. Assessment is read-only by
  default. Not for code changes, implementation briefs, security review, or PR correctness review.
---

# Audit codebase

Assess standards conformance, verification credibility, and structural maintainability together in
one investigation and one prioritised set of recommendations. Retaining the current design or local
standard is a valid outcome. Ordinary repairs never need a baseline audit. Read
[select-relevant-standards.md](references/select-relevant-standards.md) directly alongside
`AGENTS.md`. The recipient's active workflow retains planning, delegation, implementation, and
delivery; this skill adds no second coordinator.

**Operations:**
- **Assessment (default, read-only):** Follow Stages 1–3 below. Do not edit code, tests, standards,
  CI, branch protection, installation links, or project records; do not install tools, incur external
  cost, or open PRs. Safe disposable probes and ordinary test-cache writes are permitted.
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
the profile-default rule in Stage 1 Step 3 without pausing for confirmation.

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
highest-consequence paths within turn limits, and list surveyed-only lower-risk subsystems under
`Unverified limits` rather than exhausting context or claiming full coverage from a shallow pass.
Distinguish **repository-wide**, **component-specific**, and **shared/cross-component** controls (a
correct helper does not prove callers use it correctly). When installed, run the read-only
mechanical baselines in
[automated checkers](references/select-relevant-standards.md#automated-checkers) (Betterleaks and
`deslop-please`) before deeper investigation, falling back to manual inspection when unavailable.

Follow selected consumer workflows through callers, implementation, config, state changes, CI, and
retained results across three lenses (not three separate reviews):
- **Implementation protection:** Which mechanism upholds the outcome across bypasses, invalid
  inputs, authorization/tenant boundaries, failure/recovery, timeouts/limits, and concurrency?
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

- **Maintainability:** Spot scattered domain rules, callers reconstructing ordering/recovery,
  useless shallow indirection, dead exports or orphan helpers, unjustified branching complexity,
  optional-field or boolean-flag bags where discriminated unions belong, field leaks, module
  cycles/tangles, oversized files or wide sibling sprawl, mocks hiding composition bugs, and brittle
  tests, tied to concrete caller or maintenance burden (consolidate shallow wrappers without creating
  god-files; decline any lint whose noise outweighs protection; do not build formal models for
  imagined paths).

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

**Classify findings cleanly** (group one root cause into one finding, distinguish code defects from
missing evidence or unclear intent, and preserve artifact-role exclusions per
[governance.md](references/governance.md#2-artifact-roles-within-selected-scope)):

- **Finding type:** `Defect` (concrete correctness, security, or durability bug outside cited
  obligations), `Violation` (evidence establishes an applicable obligation is unmet),
  `Verification gap` (evidence does not prove the claim or contract is ambiguous; name who can
  settle it), or `Proposal` (optional improvement or adoption candidate beyond current obligations).
- **Severity:** `High` (consequential data loss, wrong durable effect, security/authz exposure, or
  core requirement failure), `Medium` (bounded reliability, verification, or maintenance weakness),
  or `Low` (minor friction/drift). Judge exposure from actual callers and usage.
- **Status:** `Enforced` vs. `Unenforced / Unverified` (distinguish declared policy from executed,
  blocking protection).

Cite exact owning document, stable ID, and source revision beside each standards conclusion.

## 3. Recommend and report

Recommend repair, verification, clarification, adoption, retention, or deferral at **decision depth**
(do not write implementation designs, file inventories, or migration plans unless requested). For
consequential structural or adoption proposals, compare the strongest feasible alternative (including
retaining the current design), note migration/upkeep tradeoffs qualitatively (no invented hours or
scores), and keep independently selectable decisions separate. Prioritise consequential missing
protection over easy cosmetic wins.

### Report the assessment

Write concisely in clear, concrete prose while preserving exact IDs and limits. Default to a
compact, decision-first report that helps the user choose scope and value without wading through
check inventories or implementation detail (never force empty sections, tables, finding counts, or
compliance percentages):

1. **Bottom line (1 to 2 sentences):** State the assessed boundary/revision, what is already
   `Enforced` and healthy (needing no refactoring), and whether adopted rules or the `Lightweight`
   default lens applied.
2. **Actionable items grouped by decision type** (omit empty groups):
   - **Fix now:** Concrete `Defect` bugs (correctness, security, durability) and `Violation` items
     against existing obligations.
   - **Policy and scope decisions:** `Verification gap` or adoption items requiring a user call
     (such as CI gate scope or new standards). Present concise A/B/C options inline; for
     standards-adoption options, include the
     [explicit confirmation details](references/governance.md#confirm-proposed-adoption) (IDs or
     profile, pinned source revision, scope, exceptions, and unresolved gaps) directly with the
     options rather than repeating them in a separate block.
   - **Optional hardening and guardrails:** Deferrable `Proposal` improvements so the user picks
     only what earns its cost.

   Keep each item concise: title plus inline tag (`Defect` / `Violation` / `Verification gap` /
   `Proposal`, severity, qualitative effort, and `Unenforced` or `Unverified` when declared policy
   differs from execution), **Where** (exact file or component link), **Risk / Issue** (concrete
   consequence, citing exact owning document, stable ID, and pinned source revision when a standard
   applies), and **Value** or **Options** (including retaining the current design for consequential
   structural or adoption choices). Omit implementation-ready detail (`constraints/behaviour to
   retain`, `dependencies`, `next justified step`) from the initial reply unless requested.
3. **Unverified limits (1 short line or compact bullets):** State only `Unenforced / Unverified`
   controls and checks that were skipped, blocked, or offline (such as deselected suites or
   unverified remote branch protection), and mention a deferral only if it affects a decision.
4. **Selection prompt:** Ask which items and options the user wants to act on, keeping unconfirmed
   adoption proposals as proposals per
   [explicit confirmation](references/governance.md#confirm-proposed-adoption).

Emit an expanded report (adding per-item constraints/behaviour to retain, sources, evidence limits,
dependencies, and next justified step, plus `Enforced` vs. `Unenforced / Unverified`
existing-protection summaries and full retention notes) only when the user explicitly requests a
full, detailed, or archival audit report. When selected findings move forward, hand intended
improvements, sources, constraints to retain, evidence limits, unsettled business or architectural
decisions, and unresolved dependencies to the recipient's active workflow and responsible owner
without starting implementation or creating a second tracker.
