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
standard is a valid outcome. Ordinary repairs never need a baseline audit—read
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
sources; keep cross-component reconciliation with that owner. Focused assessments and refreshes
stay in the current context. Disclose if fresh isolation is unavailable. If neither the user
request nor scoped `AGENTS.md` specifies a [profile](references/profiles.md) or individual
standards, tell the user that the audit is defaulting to `Lightweight` before dispatching or
starting the investigation.

## 1. Establish scope and standards

1. **Bound the subject:** Use the repository, subsystem, or concern the user names. Focused reviews
   stay within their boundary and do not claim general conformance.
2. **Map components & artifact roles:** Establish purpose, stack, execution model, revision, local
   changes, consumer entry points, and cross-component contracts from code/manifests. Separate
   **conformance subjects** from **supporting evidence** (evaluation fixtures, reference apps,
   generated code, archived work) per [governance.md](references/governance.md#2-artifact-roles-within-selected-scope).
   Never execute archived implementations (including via callers/wrappers), and never impose
   new-repo defaults on an existing repository.
3. **Separate obligations from candidates:** Read user instructions, scoped `AGENTS.md`, accepted
   requirements/ADRs, and any adopted [profile](references/profiles.md) (`Lightweight` or
   `Production`) or individual standards at their **pinned source revision** per
   [governance.md](references/governance.md#1-applicability-and-scope-rules). If neither the user
   request nor scoped `AGENTS.md` specifies a profile or individual standards, default the
   assessment lens to `Lightweight` and explicitly notify the user before proceeding with the
   investigation (noting they can switch to `Production` if needed; defaulting an assessment never
   adopts standards into `AGENTS.md`). Under a named profile (adopted or default), evaluate
   requirements **IN** that profile (treating adopted or user-instructed items as obligations and
   unadopted default items as `Proposal` rather than `Violation`) and do not propose requirements
   **OUT** of it unless a promotion trigger (`SETUP-A02`) applies. If an adopted source is missing
   or rules conflict, cite both and leave only dependent conclusions unassessed.
4. **Navigate & screen before deep dives:** Use
   [select-relevant-standards.md](references/select-relevant-standards.md) to load only matching
   files under `references/standards/`. Exclude a requirement only from source conditions or
   accepted scope, not anticipated migration cost.

| Statement | How to assess it |
|---|---|
| Required property (`DOMAIN-R01`, etc.) | Check the promised outcome; an equivalent mechanism satisfies it. |
| Package/tool choice (`PY-R01`, etc.) | Apply repository, language, purpose, production, and adoption conditions; another tool does not satisfy an explicit adopted tool requirement. |
| Triggered action (`VERIFY-A03`, etc.) | Assess task evidence when in scope; separate process findings from code defects. |
| Guidance / methods | Enforce applicability first; descriptive mechanisms are advice unless adopted by a cited requirement. |

## 2. Investigate and develop findings

Select deeper investigations by consequence, exposure, uncertainty, shared impact, and planned
work—including material obligations with no apparent tests or safeguards. Distinguish
**repository-wide**, **component-specific**, and **shared/cross-component** controls (a correct
helper does not prove callers use it correctly). When `deslop-please` is installed, run the
read-only mechanical baseline in [automated checkers](references/select-relevant-standards.md#automated-checkers)
before deeper investigation, falling back to manual inspection when unavailable.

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
  useless shallow indirection, field leaks, module cycles/tangles, oversized files or wide sibling
  sprawl, mocks hiding composition bugs, and brittle tests—tied to concrete caller or maintenance
  burden (consolidate shallow wrappers without creating god-files; decline any lint whose noise
  outweighs protection; do not build formal models for imagined paths).

**Focused companion methods (optional, proportional):** Trace unfamiliar execution flows and
downstream caller impact directly from entrypoints and state changes, exercise real behaviour
within read-only bounds, delegate detailed Python/React/Next.js test audits or pruning to
[audit-tests](../audit-tests/SKILL.md) when available, review READMEs against
[documentation.md](references/standards/documentation.md), review skills read-only against
[skill-review.md](references/skill-review.md), and apply bundled
[design.md](references/standards/design.md) and
[test consolidation](references/standards/verification.md#replace-tests-after-consolidation)
methods.

**Safe bounded execution:** Inspect imports, subprocess targets, discovery, and symlinks before
running any check. If a required check reaches prohibited archived code, block it, report the gate
unverified, and continue independent permitted checks without rewriting required commands. Run the
cheapest relevant check (plus a valid control for suspected bypasses where feasible); do not run
every suite just to inflate pass counts.

**Classify findings cleanly** (group one root cause into one finding; distinguish code defects from
missing evidence or unclear intent; never recommend refactors on excluded evaluators/fixtures):

- **Finding type:** `Violation` (evidence establishes an applicable obligation is unmet),
  `Verification gap` (evidence does not prove the claim or contract is ambiguous—name who can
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

Write concisely in clear, concrete prose while preserving exact IDs and limits. Return four concise
sections in order (a few paragraphs suffice for small reviews; never force empty tables, finding
counts, or compliance percentages):

1. **Overall assessment:** Assessed boundary, leading conclusion, why the top recommendation matters
   most, and compliance vs. adoption distinction.
2. **Existing protection:** Only current controls needed to interpret recommendations/retentions,
   marking `Enforced` vs. `Unenforced / Unverified` (no check inventories).
3. **Recommended changes and decisions:** Ranked actionable items—finding type, severity, affected
   component, evidence/clause, consequence, benefit, qualitative effort, behaviour to preserve,
   dependencies, and next justified step.
4. **Retain, defer, and limits:** Material retentions/deferrals, unassessed scope, and what checks
   established vs. left unverified (distinguishing source inspection, retained results, and fresh
   runs without repeating per-item limits).

Finish new adoption proposals with the
[explicit confirmation step](references/governance.md#confirm-proposed-adoption) (keeping
unconfirmed proposals as proposals). When selected findings move forward, hand intended
improvements, sources, constraints to retain, evidence limits, unsettled business or architectural
decisions, and unresolved dependencies to the recipient's active workflow and responsible owner—
without starting implementation or creating a second tracker.
