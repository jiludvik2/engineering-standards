---
name: audit-codebase
description: >-
  Assess a repository or named subsystem for technical-standards gaps and concrete improvements
  to structure, interfaces and tests. Recommend prioritised repairs, adoption decisions and
  simplifications across any technology stack. Use for a standards audit, codebase improvement
  assessment or bounded architecture/refactoring assessment. Also author or maintain repository-local
  standards policy when expressly requested, recording selected shared requirements without copying
  their prose. Assessment is read-only by default. Not for code changes, implementation briefs,
  security review or PR correctness review.
---

# Audit codebase

Assess standards conformance and structural maintainability together in one investigation and one
prioritised set of recommendations. A finding may justify retaining the current design or local
standard. The active execution workflow retains planning, delegation, implementation, and delivery;
this skill adds no second coordinator and is never a prerequisite for ordinary coding (read
[select-relevant-standards.md](references/select-relevant-standards.md) directly for implementation).

**Operations:**
- **Assessment (default, read-only):** Follow Stages 1–3 below. Do not edit code, standards, CI,
  installation links, or project records; do not install tools or open PRs. Safe disposable probes
  and ordinary test-cache writes are permitted.
- **Repository-local policy authoring (only when expressly requested):** Follow
  [Update repository standards](references/update-repo-standards.md), reusing adequate prior
  evidence. For a combined audit + policy request, obtain
  [explicit confirmation](references/update-repo-standards.md#confirm-proposed-adoption) before
  recording new adoptions.

### Assign the assessment

For a new broad codebase or standards audit (including baseline selection), default to one fresh
assessment owner receiving the user request, repo/revision, governing instructions, exclusions, and
standards sources; keep cross-component reconciliation with that owner. Focused assessments and
refreshes stay in the current context. If fresh isolation is unavailable, disclose that limit and
run in the current context.

## 1. Establish scope and standards

1. **Bound the subject:** Use the repository, subsystem, or concern the user names. A general audit
   covers adopted obligations, direct mandates, worthwhile shared adoption candidates, and
   consequential maintenance weaknesses; a focused architecture/refactoring review stays within its
   boundary and does not claim general conformance.
2. **Map components & artifact roles:** Establish purpose, stack, execution model, revision, local
   changes, consumer entry points, and cross-component contracts from code/manifests (not just
   directory listings). Separate **conformance subjects** from **supporting evidence** (evaluation
   fixtures, reference apps, generated code, archived work) per
   [applicability and governance](references/applicability-and-governance.md). Apply exclusions
   consistently to compliance, adoption, and optional maintainability findings; never execute
   archived implementations (including via callers/wrappers), and never impose new-repo defaults on
   an existing repository.
3. **Separate obligations from candidates:** Read user instructions, scoped `AGENTS.md`, accepted
   requirements/ADRs, and configured standards at their **pinned source revision** (never substitute
   installed latest). Reading or assessing bundled standards never adopts them. If an adopted source
   is missing or rules conflict, cite both and leave only dependent conclusions unassessed.
4. **Navigate & screen before deep dives:** Use
   [select-relevant-standards.md](references/select-relevant-standards.md) (`#applicability`,
   `#reference-types`, `#select-components-and-technology`, `#find-guidance-for-the-task`, and
   `#development-default-conditions` when setup applies). Screen material requirement groups against
   repository purpose and operations before chasing convenient checks; exclude a group only from
   source conditions or accepted scope, not anticipated migration cost.

| Statement | How to assess it |
|---|---|
| Required property (`DOMAIN-R01`, etc.) | Check the promised outcome; an equivalent mechanism satisfies it. |
| Required setup/tool choice (`PY-R01`, etc.) | Apply repository, language, purpose, production, and adoption conditions; another tool does not satisfy an explicit tool requirement. |
| Contributor action (`VERIFY-A03`, etc.) | Assess task evidence when in scope; keep process findings separate from code defects. |
| Applicability rule / guidance | Enforce applicability before conformance; treat guidance/examples as mandatory only when adopted by a cited requirement. |

## 2. Investigate and develop findings

Select deeper investigations by consequence, exposure, uncertainty, shared impact, and planned
work—including material obligations with no apparent tests or safeguards. Distinguish
**repository-wide**, **component-specific**, and **shared/cross-component** controls (a correct
helper does not prove callers use it correctly).

Follow selected consumer workflows through callers, implementation, config, state changes, and
verification across four lenses (not four separate reviews):
- **Implementation protection:** Which mechanism upholds the outcome across bypasses, invalid
  inputs, failure/recovery, and concurrency?
- **Detection & enforcement:** Check actual collection, exclusions, assertions, failure propagation,
  skips, and remote enforcement (a workflow file does not prove branch protection).
- **Observable verification:** Check repeatability from documented prerequisites; separate unit
  helpers from integration/consumer proof and metadata checks from runtime behavior.
- **Maintainability:** Spot scattered domain rules, callers reconstructing ordering/recovery,
  useless indirection, mocks hiding composition bugs, and brittle tests—tied to concrete caller or
  maintenance burden (fewer files/tests alone is not an improvement).

**Supporting skills and local methods (optional, proportional):** Trace entrypoints, callers, state
transitions, and affected consumers directly when investigating unfamiliar flows or proposal impact,
exercising behavior against real artifacts where proportionate. Delegate to sibling skills when
available and return judgments here for reconciliation—`audit-verification` (verification coverage/
enforcement), `audit-tests` (focused test protection/pruning)—and apply bundled local methods for
[repository guidance review](references/actions-and-methods/documentation.md#docs-m02),
[skill instruction review](references/skill-review.md),
[design boundaries](references/actions-and-methods/design.md#design-m05), and
[test consolidation](references/actions-and-methods/verification.md#replace-tests-after-consolidation).

**Safe bounded execution:** Inspect imports, subprocess targets, discovery, and symlinks before
running any check. If a required check reaches prohibited archived code, block it, report the gate
unverified, and continue independent permitted checks (never rewrite a required command to claim it
passed). Run the cheapest relevant check (plus a valid control for suspected bypasses where
feasible); do not run every suite just to inflate pass counts.

**Classify findings cleanly** (group one root cause into one finding; keep observations, risks, and
hypotheses distinct; never recommend internal refactors on excluded evaluators/fixtures):

| Classification | Meaning |
|---|---|
| **Requirement violation** | Evidence establishes an applicable obligation is unmet. |
| **Verification gap** | Evidence does not establish the property or action (missing historical output does not prove defect). |
| **Unclear requirement** | Ambiguity prevents a sound verdict; name who can settle it. |
| **Optional improvement** | Concrete benefit beyond current obligations (keep proposed adoption separate from violations). |

Cite exact owning document, stable ID, clause link, and source revision beside each standards
conclusion. Before reporting, reconcile full requested coverage so inventory/metadata checks never
masquerade as behavioral verification and material unassessed gaps stay explicit.

## 3. Recommend and report

Recommend repair, verification, clarification, adoption, retention, or deferral at **decision depth**
(do not write implementation designs, file inventories, or migration plans unless requested). For
consequential structural or adoption proposals, compare the strongest feasible alternative (including
retaining the current design), note migration/upkeep tradeoffs qualitatively (no invented hours or
scores), and keep independently selectable decisions separate.

Keep **severity**, **confidence**, and **priority** distinct (`Critical`: catastrophic loss/
compromise needing containment; `High`: consequential data loss, wrong durable effect, security
exposure, or core requirement failure; `Medium`: bounded reliability/verification/maintenance
weakness; `Low`: minor friction/drift). Judge exposure from actual callers/usage (never inflate
with hypothetical deployments; unknown exposure is not zero). Prioritise consequential missing
protection over easy cosmetic wins.

### Report the assessment

Apply [clear findings guidance](references/actions-and-methods/documentation.md#write-clear-findings)
while preserving exact IDs and limits. Return four sections in order (a few paragraphs suffice for
small reviews; never force empty tables, finding counts, or compliance percentages):

1. **Overall assessment:** Assessed boundary, leading conclusion, why the top recommendation matters
   most, and compliance vs. adoption distinction.
2. **Existing protection:** Only the current controls needed to interpret recommendations/retentions,
   separating required, implemented, enforced, and verified status (no check inventories).
3. **Recommended changes and decisions:** Ranked actionable items—what changes, affected component,
   evidence/clause, consequence, benefit, qualitative effort, behavior to preserve, dependencies,
   and next justified step.
4. **Retain, defer, and limits:** Material retentions/deferrals, unassessed scope, and what checks
   established vs. left unverified (distinguishing source inspection, retained results, and fresh
   runs without repeating per-item limits).

Finish new adoption proposals with the
[explicit confirmation step](references/update-repo-standards.md#confirm-proposed-adoption) (keeping
unconfirmed proposals as proposals). When selected findings move forward, hand intended
improvements, sources, constraints to retain, verification expectations, evidence limits, and
unresolved domain/design decisions (with their responsible decision-maker) to the recipient's active
workflow and existing task record—without starting implementation or creating a second tracker.
