---
name: audit-verification
description: >-
  Assess whether a repository or subsystem's verification provides credible protection for important
  outcomes. Examine coverage, evidence, repeatability, check execution, CI and merge enforcement,
  and maintenance burden. Use for verification assessments and recommendations to improve checking
  arrangements. Read-only; not implementation, routine test execution, a detailed test-suite audit,
  or standards adoption.
---

# Audit verification

Explain what the existing verification establishes, which important claims remain unsupported,
and which improvements would provide the most useful additional protection.

Own the assessment and recommendations for a standalone request. When supporting a broader
assessment, own the assigned verification judgments and return their evidence, uncertainty and
recommended action. The broader owner reconciles cross-component findings and overall priority.
Using this skill does not require another agent. The active lead retains delegation and execution.

## Establish the question and boundary

Use the repository, subsystem or verification concern the user names. Establish the supported
operations, components, revision and local changes. Include shared checks and consumer connections
where they affect the requested scope. A focused assessment need not audit the whole repository.

Read applicable instructions and accepted requirements, contracts and checking policy. Derive
important outcomes and failure conditions from these sources and supported use, rather than only
from existing tests. Distinguish accepted obligations from engineering recommendations. If intended
behavior or applicability is unsettled, identify the decision needed and continue independent work.
Do not invent thresholds, required tools, deployments or standards adoption.

When shared standards apply, use their selected revision and conditions. For the bundled library,
read [selection and applicability](../audit-codebase/references/select-relevant-standards.md),
then the relevant [verification requirements](../audit-codebase/references/requirements/verification.md)
and [verification actions and methods](../audit-codebase/references/actions-and-methods/verification.md).
Follow topic-specific guidance when judging evidence for outcomes such as migration recovery or
communication compatibility. Keep the standards in their maintained library. Reading this skill or
its references does not adopt them. If a source is unavailable, disclose the dependent limit and
continue with available governing sources and direct inspection.

Keep assessment read-only. Do not edit source, tests, policy, CI, branch protection, installation
or project records. Save a report only when requested. Safe disposable probes and test caches are
permitted within existing permissions. Do not install dependencies, mutate live systems, use
credentials or incur material external cost. An improvement request here produces recommendations;
implementation needs separate authorization through the active execution workflow.

## Trace protection from outcome to result

Map important outcomes to the implementation and checks claimed to protect them. Include material
components or failure paths with no apparent checks. Select deeper inspection by consequence,
exposure and uncertainty. Sample similar checks only after establishing why they are comparable,
and state material coverage limits. A command inventory is a starting point, not the assessment.

Use these questions where relevant to the selected scope:

| Concern | What to establish |
|---|---|
| Protection | Which important behaviors, failures, boundaries and cross-component contracts receive evidence, and which remain unsupported? |
| Credibility | Does the method establish the claimed property, with justified expected results and meaningful assertions? What do mocks, substitutes, static analysis or metadata checks leave unproved? |
| Execution | Are intended checks actually collected and selected? Do wrappers, retries, exclusions, skips or failure handling conceal a missing or failed check? |
| Repeatability | Can another person run the relevant checks from documented prerequisites and obtain interpretable results with controlled inputs and configuration? |
| Enforcement | Do local commands, CI selection and required delivery gates cover the intended changes and consumers? Does a failed result block where policy requires it? |
| Maintenance | Which brittle, redundant, unreliable or costly checks impede useful feedback? What distinct protection must remain if they change? |

Inspect implementation, tests, runners, configuration, documented commands and relevant retained
results together. Match the method to the claim. A focused unit test may adequately establish pure
logic; a mocked dependency does not establish actual integration. Passing tests, syntax validation,
package metadata and counts do not establish every behavioral claim. A workflow declaration does
not establish remote enforcement. Treat unavailable remote settings as unverified, not absent.

Use `audit-tests` when available and proportionate for detailed test coverage, assertions,
reliability or pruning judgments within its supported scope. Read its entrypoint and provide the
accepted outcomes, selected tests and assessment boundary. Reuse its findings rather than repeat
the audit. For other verification methods or technologies, inspect the relevant mechanism directly.
Use existing project verification skills to exercise behavior when suitable; this assessment does
not create a new driver or make running every suite a prerequisite.

Before executing target commands, inspect effective imports, subprocess targets, discovery,
fixtures and resolved paths for prohibited behavior or excluded archived implementations.
Distinguish an assessment exclusion from an execution prohibition. Preserve required coverage:
identify the excluded implementation before blocking a command, report its required gate unverified,
and continue permitted independent checks. A narrower probe does not replace a required command.

Choose bounded existing checks or safe probes that answer the material uncertainty. For a suspected
bypass or false success, compare the violating case with a valid control when feasible. Inspect
the actual result and failure propagation, not just the exit code. If execution is unavailable,
state what source inspection establishes and what remains unverified without changing the environment.

Separate configured protection, actual implementation, enforcement and observed verification.
Retained output describes its recorded revision, environment and scope. A fresh run establishes
a new result. Missing historical output does not prove that a check never ran or that the
implementation is missing. A proposed safeguard is not evidence of present protection.

## Recommend useful improvements

Reconcile the requested coverage before concluding. Group observations about one underlying cause,
including across tests, runners and CI. Keep distinct decisions separate. Explain when an apparent
verification gap instead needs an implementation repair or a decision about intended behavior.
Coordinate those dependencies with the broader assessor without taking over architecture or policy.

Prioritize additional protection for consequential outcomes over convenient cosmetic work. Compare
consequences, exposure, confidence and dependencies against existing controls. Explain the benefit
beyond those controls and use implementation effort, verification cost, disruption and upkeep to judge
feasibility and sequence, not as an automatic benefit-to-cost ratio. Explain why the leading choice
matters more than plausible alternatives. Keep severity, confidence and priority distinct. Use
supported qualitative judgments; do not invent hours or numerical scores. Compare retaining the
existing arrangement where it is credible. Preserve distinct failure detection when recommending
consolidation, and separate adoption proposals from repairs to accepted obligations.

Apply the local [clear findings guidance](../audit-codebase/references/actions-and-methods/documentation.md#write-clear-findings).
Preserve governing clauses, requirement IDs, technical meaning, and evidence limits.
Return these elements in order. A focused assessment can use a few paragraphs without headings:

1. **Overall assessment.** State the assessed boundary and most consequential supported conclusion.
   Explain why the leading recommendation matters most and surface uncertainty that could change it.
2. **Existing protection.** Summarize only the controls needed to understand the recommendations or
   retention decisions. Distinguish configured, implemented, enforced and observed protection where
   it matters. Do not reproduce a check inventory.
3. **Recommended changes and decisions.** Name what should change, the affected outcome and component,
   evidence, consequence, additional benefit and likely effort. Explain the intended improvement
   independently of any suggested remedy. Include material scope, behavior and constraints to preserve
   before the reader selects a change. Keep the governing clause and item-specific uncertainty beside
   the conclusion. Rank actionable changes and unresolved decisions, keep independently selectable
   choices separate, and identify dependencies and the next justified action.
4. **Retain, defer and limits.** Explain material retention or deferral choices not already covered.
   State consequential unassessed scope and what verification establishes or leaves unverified.
   Distinguish source inspection, retained results and fresh runs without repeating limitations
   already beside the affected conclusions.

Combine compatible observations around causes and state shared qualifications once. Do not force
repeated item fields, a report file, finding count, coverage percentage or implementation plan.
Do not turn the report into a row for every check or reproduce the investigation.

For a selected change, preserve the intended outcome, source evidence, behavior and constraints to
retain, evidence limitations, unresolved decisions and the next justified action when handing it to
the user's preparation process or active lead. Reuse existing task records and permission limits.
Selection alone grants no implementation permission. Return delegated conclusions to the broader
assessment owner for reconciliation. Do not start a second plan or assessment coordinator.
