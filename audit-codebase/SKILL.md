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

Find changes that make supported behaviour safer and easier to understand, modify and test.
Assess standards and maintainability together, using one investigation and one prioritised set of
recommendations. A finding may justify retaining the current design or local standard.

The active lead retains planning, delegation, configured models, implementation and delivery.
This skill supplies assessment and bounded local policy authoring, not another coordinator or a
prerequisite for ordinary coding. The user's existing execution workflow remains in control.

The bundled [standards selector](references/select-relevant-standards.md) locates the default shared candidates.
It defines applicability and reference types, and routes tasks and technology groups. Honour externally adopted
sources and their selected revisions. Installing, reading, assessing, or invoking this skill does
not adopt the bundled standards. An instruction to follow a specified standard does.

Ordinary implementation does not invoke this assessment. Read the selected revision's `select-relevant-standards.md` directly,
then its routed requirements, procedures, and guidance within adopted or explicitly instructed scope.

Select the operation from the request:

- Assessment is read-only by default. Follow the three assessment stages below.
- When the user expressly requests repository-local standards policy creation or maintenance, read
  [Update repository standards](references/update-repo-standards.md). Use that procedure for the authorized edits.
  Reuse an adequate prior assessment or inspect the evidence needed for the selected policy decision.
  A full audit is not a prerequisite.
- For a combined assessment and policy request, assess the requested boundary, present the proposed
  adoption, and obtain [explicit confirmation](references/update-repo-standards.md#confirm-proposed-adoption)
  before recording it. A selection the user has already confirmed needs no repeated confirmation.

Permission to edit policy does not itself decide which substantive standards to adopt.
This skill does not prepare implementation briefs. When a brief is requested, hand the selected
findings to the user's preparation process or active execution lead. Neither route is
a prerequisite for assessment or local policy authoring. Follow the handoff instructions below
when selected findings are taken forward.

### Assign the assessment

For a new broad codebase or standards assessment, the active lead defaults to one fresh assessment
owner without inherited conversation. This includes assessments needed to select a new local baseline.
Keep configured model selection and dispatch with the lead. Give the owner the user's request and
scope corrections, repository location and revision, governing instructions, accepted decisions,
exclusions, permissions, standards sources, and relevant primary evidence with its limits.
Preserve accepted constraints and user concerns about disruption. Do not substitute the lead's
preferred requirement shortlist or presumed adoption costs for the assessment question.

The owner follows the three assessment stages below.
An agent already assigned this role performs the assessment; it does not dispatch another assessment
owner. Keep applicability, investigation selection, prioritisation and cross-component reconciliation
with that owner. Do not divide those judgments among autonomous component assessors. Specialists own
their assigned technical assessments and return conclusions, evidence, limits and recommendations.
The owner reconciles those judgments with the whole assessment. Ordinary inspection needs no further agents.

Focused assessments, targeted refreshes, and policy edits recording an adequately assessed accepted
selection can stay in the current context. They do not require a fresh broad assessment.
If fresh-context execution is unavailable or not permitted, disclose that limit and apply the same
assessment procedure in the current context. Do not claim context isolation that did not occur.
If capacity prevents material coverage, identify it as unassessed rather than narrowing the claim silently.

The owner returns the assessment to the lead. Before using it to select local standards, the lead
checks the returned coverage, support and gaps against the requested boundary. Missing material
coverage is unfinished assessment work, not a reason to adopt only the examined requirements.
Continue through the active workflow without adding a second assessment or report. Apply the
[adoption confirmation step](references/update-repo-standards.md#confirm-proposed-adoption) to new proposals.

The assessment has three stages. Revisit earlier scope or source conclusions when new evidence
changes their basis. Develop findings during investigation and reconcile coverage before recommending
action. Return one assessment rather than separate stage reports.

## 1. Establish scope and standards

Use the repository, subsystem, operation or concern the user names, otherwise the current repository.
State the selected coverage before inspection:

- A general codebase assessment or standards audit covers compliance with adopted requirements and
  current user or organisation mandates, worthwhile shared adoption candidates, and consequential
  maintenance weaknesses within the named boundary.
- A focused architecture, interface or refactoring assessment selects the relevant standards and
  structural questions. Do not expand it into an unrelated CI or repository-wide standards audit.

These scope choices do not create separate standards and architecture workflows.
A focused review does not establish general conformance.
For a proactive structural assessment, choose a bounded scope from important operations and planned
work. A recorded failure is not required. Recent changes can guide sampling, but churn proves no defect.

Establish purpose, stack, supported execution or deployment model, revision and local changes.
Distinguish the requested assessment boundary from installation or deployment units, change impact,
and required delivery checks. Map the active applications, libraries, tools, skills and shared
infrastructure within scope. Identify their responsibilities, consumer entry points, dependencies
and cross-component contracts from guidance, manifests, configuration and source. A directory listing
does not establish these relationships or component independence. Reuse existing maps and records.

Classify artifacts by their role and supported context, separating conformance subjects from
supporting evidence. Use the governing source's applicability rules at the selected revision and
accepted local scope decisions. Apply this boundary to compliance, candidate adoption, and optional
maintainability findings. Executability, filenames, and location alone do not bring supporting
material into scope. Do not silently narrow existing adopted scope or expand the requested boundary.
If the source supplies no role defaults, establish roles from supported use and accepted local
decisions without inventing a new adoption. Clarify unknown roles before drawing dependent conclusions.
Follow each exclusion's actual terms, including archive rules and resolved symlink targets.
An assessment exclusion need not prohibit relevant inspection or execution as evidence. A prohibition
on executing archived implementations still applies through active callers, tests and wrappers.
A general assessment request does not itself include archived work.
Do not invent a deployment, promote a spike or impose new-repository defaults on an existing repository.

Keep assessment read-only. Do not edit source, standards, check configuration, installation links
or project records. Save an assessment, including in an existing task record, only when
explicitly requested. Do not publish issues or pull requests merely because this skill was invoked.
Use disposable locations for safe probes and fault injection. Ordinary scratch and test-cache writes
are permitted. Assessment does not authorize dependency installation, production mutation, credential
use or material external cost. Authorized local policy work follows the active lead's existing Git
and delivery permissions, including permitted publication. Neither operation authorizes code changes,
checker or CI configuration changes, tool installation, global standards edits, or new infrastructure.
Do not change required-check coverage or fix excluded findings. Supporting workflows grant no extra permission.

### Establish standards and accepted intent

Read applicable user instructions, scoped AGENTS.md files and their referenced standards. Resolve
actual paths, including user-level sources outside the checkout. Inspect accepted requirements,
domain meanings and architectural decisions where they govern the operation. Use existing records,
not prescribed glossary or ADR filenames. Distinguish accepted intent, implemented behaviour and
observed failures. Check whether an apparent problem has been addressed or deliberately retained.
Do not derive intended behaviour solely from the implementation or tests that repeat it. If governing
sources conflict or leave a material rule unsettled, identify the missing decision. Name who can
settle it. Cite both conflicting sources and continue independent assessment without inventing the rule.

Distinguish obligations from candidate guidance, regardless of where their files live:

- Existing repository rules and current user or organisation mandates remain binding.
- Repository `AGENTS.md` identifies adopted shared requirements directly or through accepted policy.
  Establish the selected requirements, source revision, scope, exceptions and agreed transition.
  Explicit user instructions can select standards for a task before policy records them.
- Configured shared sources supply candidates for adoption. The bundled
  [standards selector](references/select-relevant-standards.md) supplies the default candidates. An external
  source, including a personal standards directory, can replace or supplement that comparison.
  Its location, installation, reading, assessment or skill invocation does not adopt the collection.

Record source paths, revisions, adoption conditions and material uncommitted changes in working
context or a permitted existing record. Follow instruction precedence and the selected fixed revision.
Do not substitute the installed latest copy. If an adopted source is missing, leave dependent
conclusions unassessed and continue independent inspection. Missing access does not remove obligations.
An instruction to follow a specified standard establishes adoption even if revision or scope metadata
is incomplete. Clarify consequential uncertainty without treating existing obligations as absent.
If no standards are discoverable, state that no compliance baseline was established and label
engineering recommendations accordingly. Ask for a source only when the answer depends on it.

Use the selected source's applicability and navigation. For the bundled library, read
[applicability](references/select-relevant-standards.md#applicability),
[reference types](references/select-relevant-standards.md#reference-types),
[component and technology selection](references/select-relevant-standards.md#select-components-and-technology)
and its [task lookup](references/select-relevant-standards.md#find-guidance-for-the-task).
Read [development-default conditions](references/select-relevant-standards.md#development-default-conditions)
when setup requirements apply. This selects material without adopting it. For external standards,
use their own definitions, conditions and navigation at the selected revision.

Read definitions and applicability before mechanism guidance. A document called an implementation
guide may contain mandatory contributor procedures. Use its classifications and identifiers.
The bundled library uses `R` for required properties, `A` for contributor actions, and `M` for descriptive
methods within each area. External sources retain their own identifiers and classifications.

| Statement | How to assess it |
|---|---|
| Required codebase property, such as `DOMAIN-R01` | Check the promised outcome. An equivalent mechanism can satisfy it. |
| Required setup or tool choice, such as `PY-R01` | Apply repository, language, purpose, production and adoption conditions. Another tool's similar protection does not satisfy an explicit tool requirement. |
| Required contributor action, such as `VERIFY-A03` | Assess evidence of the relevant task when in scope. Keep process findings separate from codebase defects. |
| Applicability rule | Apply it before judging conformance, even without a requirement ID. |
| Guidance, context or example | Use it to understand mechanisms. Treat it as mandatory only when a governing requirement adopts it. Cite that requirement. |

An ID establishes traceability, not applicability or priority. A promise of all-or-nothing updates does
not mandate a transaction when another mechanism provides that guarantee. Simplicity guidance does not
make every wrapper a violation. Missing historical action evidence does not establish failure.

### Screen relevance before existing controls

For a general codebase assessment or standards audit, compare current obligations, local rules and
actual protection with material candidates from configured shared sources. Read the relevant groups
and their interactions, rather than only earlier findings. If a configured replacement or selected
revision is unavailable, disclose the comparison limit without silently replacing it.
A focused structural review or bounded policy decision needs only relevant obligations and must not
claim a complete comparison. Reuse adequate evidence for an accepted policy selection.

Before inspecting convenient controls in depth, screen source-defined requirement groups against
repository purpose, supported operations, component relationships and accepted scope. Identify the
outcomes they protect. Justify material exclusions from source conditions or accepted scope, not from
existing checks, current conformance or anticipated migration cost. Keep a compact coverage outline in
working context or permitted notes. No per-rule registry or saved report is required. Revise the
outline when dependencies or evidence change applicability. Broad assessment covers all material
groups and their interactions while retaining each component's scope.

Establish current support during investigation before evaluating adoption or repair. Return both
supported baseline candidates and prioritised gaps. Neither result replaces the other.

Read selected requirement ID headings with their enclosing applicability. Follow their enforcement
and verification links for mechanisms, evidence, and limits. Check the actual protection against the
required outcome; a linked method or configured tool is not proof of conformance. Apply linked
actions only under their stated triggers, without restarting selection for every citation.

## 2. Investigate and develop findings

Screen the requested scope before selecting deeper investigations. Apply this sequence within a
focused request's boundary; do not expand it to the whole repository. A small scope may need only a
brief pass. For a large heterogeneous component, repeat the mapping and selection within it.

### Screen components and control scope

For every material component and shared relationship in scope, identify its purpose, important
obligations, consequential failure modes, structural or maintenance concerns, and available evidence.
Include components with no tests or apparent safeguards. Inventory and package validation alone do
not establish that a component's behaviour is protected.

Distinguish controls by what they protect, not where their files live:

| Control scope | Inspection coverage |
|---|---|
| Repository-wide | Inspect the common policy or mechanism, its enforcement, component coverage and exceptions. Reuse that evidence where it applies. |
| Component-specific | Inspect materially different implementations and their applicable checks and supported workflows. |
| Shared or cross-component | Inspect the shared mechanism and relevant consumers, bindings, contracts and check selection. A correct helper does not establish that consumers use it correctly. |

### Select deeper investigations

Select workflows, obligations and interactions by consequence, exposure, uncertainty, shared impact
and relevant planned changes. Include important obligations with no apparent protection, rather than
selecting only code with convenient tests. Sample similar implementations only after establishing
their relevant similarities. Inspect meaningful exceptions. State material sampling limits.

### Trace outcomes and their protection

Express each material promise as a checkable outcome. Name the affected actors, objects, conditions,
exceptions and timing. Select and apply relevant concern-specific assessment methods through the
governing source's navigation, retaining their conditions. Use them to judge the outcome, not to turn
illustrative mechanisms into requirements. If a method is absent or unavailable, state the approach
used and its limits. That absence alone establishes no violation or permission for a new checking policy.

Follow selected consumer workflows through callers, implementation, configuration, dependencies,
state changes or artifacts, and verification. Inspect cross-component connections when the outcome
depends on them. Reuse current source and relevant retained evidence. Examine:

- **Implementation protection.** Identify the mechanism responsible for each required outcome.
  Establish whether supported paths, including bypasses and concurrent execution where relevant,
  preserve it. Identify what still needs judgment.
- **Detection and enforcement.** Check independently justified expected results, source and behaviour
  scope, exclusions, assertions, failure propagation and unexpected skips. Distinguish configuration,
  execution and remote enforcement. A workflow file does not establish branch protection.
- **Observable verification.** Check repeatability from documented prerequisites and inspect consequential
  results. Distinguish helper tests from full workflows, mocks from integration, and package validation
  from actual agent behaviour.
- **Maintainability.** Look for scattered domain decisions, callers that reconstruct ordering,
  configuration or recovery rules, and indirection that adds no useful responsibility. Examine helpers
  whose mocks conceal composition failures and tests that freeze replaceable structure or repeat
  protection. Connect each concern to actual caller or maintenance burden, including relevant planned
  work. Fewer files, layers or tests alone do not establish improvement.

These are investigation questions, not four mandatory independent reviews. Do not stop at tools and CI,
or omit useful simplification merely because no requirement is violated. Structural risks can justify
findings without a past incident, but a preferred design alone establishes no defect.
Inspect relevant invalid inputs, bypasses, failure, recovery or concurrency paths according to the
obligation and supported execution model. Compare a plausible violation with a valid control where
that distinction matters. Use source inspection, retained results or permitted bounded execution to
answer the actual question. Running every case is not required.

For checking obligations, compare the adopted required set with documented commands, actual collection
and exclusions, pinned configuration, and applicable CI selection and enforcement. Establish which
components, changes, shared dependencies and contracts receive required coverage. An adopted outcome
may have separate implementations in different components. Reading the requirement once does not
verify each implementation.
Do not infer a missing repository-wide checker or unified toolchain from shared Git storage alone.
Preserve unconditional gates and report unclear governing scope rather than silently changing it.
A command list or successful exit alone does not establish protection.

### Use supporting skills and checks

Use these capabilities during inspection, before reconciling coverage.

For proposed responsibilities, interfaces or dependencies, use the relevant source's methods,
including the bundled [design methods](references/actions-and-methods/design.md#design-m05).
For replacement tests, use its [consolidation method](references/actions-and-methods/verification.md#replace-tests-after-consolidation).
Methods explain choices without adopting new obligations. Keep the selected source revision and scope.
Other supporting capabilities are optional and should answer a specific question:

| Need | Reuse when available and proportionate |
|---|---|
| Understand unfamiliar execution flow | Trace the supported entry point through callers, state changes, dependencies and results. Routine inspection needs no separate agent. |
| Check downstream effects of a concrete proposal | Inspect affected callers, consumers and shared contracts beyond the proposed edit. Keep the check bounded to plausible effects. |
| Exercise behaviour and inspect results | Use existing project commands or verification drivers. Inspect the actual result at the boundary needed for the claim. |
| Assess verification coverage, evidence, execution or enforcement | `audit-verification`, for the selected concern or checking arrangement. It owns verification judgments and can use `audit-tests` for detailed test assessment. |
| Resolve uncertainty about distinct test protection | `audit-tests`, for the affected tests rather than a new suite-wide audit. |
| Assess README accuracy, reader tasks or navigation | Apply the local [documentation review methods](references/actions-and-methods/documentation.md#docs-m03) to the selected README and its sources. |
| Assess skill instructions, package mechanics or handoffs | Apply the local [agent review methods](references/actions-and-methods/agent-instructions.md#agent-m01). Check package mechanics separately with available platform tools. |

Read supporting skill entry points before use. Keep overall scope, standards interpretation,
finding classification and final prioritisation here. Specialists own their technical judgments;
reconcile their recommendations and substantiate any disagreement. Give delegates the governing
sources, exclusions and assessment question. If a supporting skill is unavailable or disproportionate, inspect code, callers and checks
directly. Do not automatically create, maintain or repair a verification skill.

For README and skill reviews, pass the selected target, governing requirements or accepted
outcomes, evidence question and read-only boundary. Request findings, not rewritten content or
generated packages. Classify and consolidate their results in this assessment. Preserve any
applicable requirement to use a specialist. Helper invocation alone does not establish conformance.

Before executing a check, establish its effective coverage from relevant imports, subprocess calls,
fixtures and discovery configuration. Resolve target paths and symlinks. Follow the applicable exclusion
rule when that coverage reaches excluded content. Distinguish an exclusion from conformance assessment
from a prohibition on execution. Relevant supporting code may run when permitted without becoming a
conformance subject. Where execution is prohibited, identify the excluded implementation before
blocking the command. Report a blocked required command and leave its gate unverified; continue
independent permitted inspection. Do not silently skip cases or rewrite the command
to claim the required gate passed. A separately documented in-scope check can provide bounded evidence.

Select the cheapest relevant existing check, with a valid control for a suspected bypass where feasible.
Do not run every suite or agent case to increase pass counts. Unavailable checks limit conclusions;
report those limits without changing the environment.

### Develop evidenced findings

For each finding, connect source locations or retained results to the affected outcome and consequence.
Label observations, source-supported risks and hypotheses honestly. Keep predicted benefits distinct
from measured results. Group one cause into one finding, even when it affects standards and maintenance.
Do not turn excluded content into findings or repair recommendations. Where an active caller depends on
excluded behaviour, report the supported consequence for that caller without assessing the dependency's
internal quality. Report what an excluded evaluator cannot establish without recommending its internal
refactoring. Leave the subject's claim unverified only when other permitted evidence does not establish
it. Independent evidence does not replace a required check or change its reported status.
Metadata inspection or permitted bounded dependency diagnosis does not expand the assessment.

| Classification | Meaning |
|---|---|
| Requirement violation | Evidence shows an applicable obligation is unmet. Source inspection can establish this without runtime reproduction. |
| Verification gap | Evidence does not establish the relevant property or contributor action. State the claim and missing evidence. |
| Unclear requirement | Meaning or applicability prevents a sound conclusion. Clarify it before claiming a breach or prescribing implementation. |
| Optional improvement | A useful change beyond current requirements, justified by concrete benefit. |

Keep proposed adoption separate from current violations. Before each standards-based conclusion,
establish the specific obligation, owning document, stable ID when available and exact clause link.
Explain its applicability, local exceptions and adoption conditions, then connect the inspected
operation, check or task evidence to the actual gap or uncertainty. Resolve citations against the
recorded source revision. If a source lacks IDs, cite its precise clause without inventing one.
A broad heading or guidance link alone is insufficient. Keep that basis beside the recommendation
and summarise shared source revisions once. Additional inspection detail belongs in working context,
not a new compliance registry.

For proposed adoption, cite the unadopted target and its conditions. For an optional simplification,
explain the practical burden and benefit without inventing a requirement.

Missing historical output does not prove an action was skipped or that code is defective. Leave the
historical action unconfirmed where evidence is unavailable. A fresh run establishes a new result.
Do not demand records the governing procedure did not require.

### Reconcile inspection coverage

Return to the component map and selected obligations. Distinguish demonstrated, partial, missing and
unverified support for material requirements, alongside maintenance weaknesses and decisions requiring
judgment. Missing evidence does not prove missing implementation. A supported requirement retains its
source conditions and assessed component scope. A passing check does not establish the whole group.
Follow newly discovered dependencies within scope when they could change the conclusion. A component with only
inventory or metadata checks must not appear behaviourally verified. Passing tests and counts of
files, packages or links do not replace this reconciliation.

Finish inspection when evidence supports the requested assessment, or identify the specific material scope
and evidence still missing. Do not claim general conformance when those gaps prevent it. Keep working
analysis in the existing context or permitted record; no permanent inventory or control registry is
required.

## 3. Recommend and report

Develop the judgments below in the assessment analysis. The report selects the results needed for
the reader's decisions; it does not reproduce the investigation or every justification considered.

Recommend repair, verification, clarification, adoption, adaptation, retention or deferral as appropriate.
Assess remedies far enough to establish a credible benefit and practical tradeoff. Connect structural
recommendations to the caller or maintenance burden they address, using the selected design methods.
Do not develop implementation designs, affected-file inventories, test plans, completion
checks or migration plans by default. Include such detail only when requested or necessary to justify
a decision. Hand a requested implementation brief to the user's preparation process.

For consequential structural or adoption recommendations, compare the strongest feasible alternative,
including retaining the current design where appropriate. Establish the decisive tradeoff and what
evidence could change the recommendation. Apply governing contributor procedures, including DESIGN-A02
where applicable. Retaining a design does not resolve an unmet applicable requirement.

Keep severity, confidence and implementation priority distinct. Judge severity within supported scope:

- **Critical:** a supported path to catastrophic compromise, irreversible loss or widespread failure
  needing immediate containment.
- **High:** consequential data loss, incorrect durable effects, security exposure or failure of a core
  required outcome.
- **Medium:** a material reliability, verification or maintenance weakness with bounded consequences.
- **Low:** minor friction or documentation drift without a demonstrated consequential failure.

Establish affected users, records, callers or operations and recoverability. Do not inflate severity
with hypothetical deployments. Unknown evidence is not automatically Critical.
Establish exposure from relevant callers, execution records, schedules, observations, recent changes
or supplied usage. Distinguish runtime frequency, authoring frequency and affected callers. Numeric
claims need a source, period, counting unit and coverage limits. Mentions are not verified invocations;
schedules are not completed runs. Unknown exposure is not zero. Do not mine unrelated private history
or require telemetry.

Prioritise protection of important outcomes and reduction of maintenance burden for the assessment's
purpose and supported users. Compare consequences, exposure, confidence, shared impact and dependencies
against existing controls.
Ease of demonstrating a finding, recent activity or a cheap remedy does not establish its priority.
Identify consequential missing protection before choosing convenient improvements.

Use implementation cost, verification effort, disruption and ongoing upkeep to judge feasibility
and sequence, not as an automatic benefit-to-cost ratio. Explain why leading recommendations matter
more than plausible alternatives. A small policy, configuration or deployment change can provide the
most important protection; its label does not determine its value. Prefer remedies that prevent
recurrence. Use qualitative estimates with an evidence-based rationale where precise effort is unknown.
State material uncertainty rather than inventing hours or scores. Rare destructive operations may
need protection before their next run; mandatory status alone does not determine order.

Evaluate supported baseline candidates and unsupported requirements worth introducing. Establish each
material requirement's practical meaning, protected benefit, current controls or gaps and ongoing
burden. Support alone does not decide adoption. Retain harmless differences with a reason and assess
whether existing support is worth maintaining as an obligation. Do not treat terminology, installed
tools or passing tests as proof of equivalent protection. Compare equivalent local mechanisms where
the requirement allows alternatives, including a justified local exception when preferable.

Do not defer a relevant requirement as intrusive merely because protection is absent. Identify the
affected workflow, plausible necessary change and cost evidence, or leave the tradeoff unresolved.
Verification cost can limit a conclusion, not erase a material candidate from the comparison.
Keep the comparison provisional until code and checking evidence support it.

Treat checker migrations, framework replacements, new required gates and broader standardisation as
adoption proposals. Establish the proposed requirements, source revision and scope, the benefit,
strongest feasible alternative, disruption to tools and workflows, affected callers and components,
migration cost, enforcement feasibility, ongoing burden, proposed transition or exceptions and decision
needed. Keep this at decision depth, not a detailed migration plan. Keep independently decidable
changes separate unless they address one evidenced cause. Dependency locking, checker adoption and
CI enforcement are not automatically one recommendation.

Assessment neither changes policy nor accepts a standard for the user. Adopted requirements apply
within accepted conditions without discretionary per-change opt-outs. Reuse maintained policy rather
than copying it. Do not weaken a rule to manufacture compliance or propose a new rule for every defect.
An explicitly authorised policy change may relax, replace or except a rule with a rationale. Preserve
the assessment against the obligations that applied at its recorded revision. Distinguish a required
control from one implemented and verified. Report missing enforcement or evidence in the response or
an authorised existing report or backlog. A policy declaration does not prove protection.

Identify decisions and dependencies where they change a recommendation's priority or what can happen
next. Accepted rules need no new approval because an assessment restates them. A full standards rewrite
is not a prerequisite for a bounded repair; an unresolved decision blocks only dependent work.
Recommend investigation when its answer could change the choice. Name the uncertainty, the decision
it affects and the evidence needed to resolve it. Missing evidence alone justifies neither a repair
nor another tool. Retain the current approach when no change has an evidenced benefit.

### Report the assessment

Apply the local [clear findings guidance](references/actions-and-methods/documentation.md#write-clear-findings).
Preserve governing clauses, requirement IDs, technical meaning, and evidence limits.
Return these elements in order. A small assessment can use a few paragraphs:

1. **Overall assessment.** State the assessed boundary, most consequential conclusion and why the first
   recommendation matters most. For general assessments and standards audits, distinguish compliance
   with adopted requirements and direct mandates from worthwhile shared adoption proposals. Surface
   uncertainty here when it changes the main recommendation.
2. **Existing protection.** Give a brief account of what current protection establishes. Select only
   the controls or component differences needed to understand a recommendation, supported baseline
   choice or justified retention. Distinguish required, implemented, enforced and verified protection
   where that distinction matters. Do not reproduce mechanism and check inventories to demonstrate
   inspection. A focused review stays within its boundary.
3. **Recommended changes and decisions.** Lead each recommendation with what should change and the
   affected capability or component. Explain the observed problem, its consequence, additional benefit,
   likely effort and decisive uncertainty. Explain the intended improvement independently of any
   suggested remedy. Carry material boundaries and behaviour to preserve where they affect what the
   reader could reasonably select. Distinguish accepted requirements from proposed outcomes.
   Present the main recommendations in priority order and explain the leading choice. For an unresolved question, say what must be established and which
   decision depends on it. Identify the next justified action, including retention when appropriate.
   Distinguish repair, verification, adoption and operational follow-up where this helps the reader;
   supporting observations need not join the main ranking. Keep independently selectable choices separate
   and show dependencies. Adoption may be central to a policy assessment; low-impact administration
   should not dominate an engineering assessment. Neither category determines priority by itself.
4. **Retain, defer and limits.** Explain material retention or deferral choices not already covered.
   State the assessment boundary and consequential unassessed scope. Summarise what verification
   establishes and which important claims remain unverified, distinguishing behavioural evidence from
   package checks. Do not repeat check totals, component inventories or limitations already beside a
   recommendation unless they change the decision. Preserve any specifically requested or governing
   evidence disclosure; cite available detail rather than creating another report or appendix.

Keep evidence and material limitations beside the conclusions they qualify. Identify the source or
observation and inspected version clearly enough for targeted revalidation. For an observed result,
include the method or relevant control and its limits where they affect the conclusion; cite retained
evidence when available. For standards conclusions,
cite the governing or proposed clause and its applicability without making IDs or classifications the
reader's main explanation. Combine compatible observations rather than producing one entry per
requirement or component. State shared qualifications once. Use concise prose and tables only when
they aid comparison; do not impose repeated item fields or turn the report into an implementation plan.

Keep severity, confidence and priority distinct in the analysis. Print severity or confidence only
when it helps interpret a recommendation. Always disclose material uncertainty, unknown exposure,
predicted benefits and unsupported conclusions. An ordered list alone does not explain priority.

Do not require implementation approaches, interface designs, file inventories, test plans, completion
checks, migration plans or work sequencing in the report. Do not force finding counts, tables,
diagrams, renderers, report files, compliance percentages or a row for every requirement. Preserve
governing IDs rather than inventing finding IDs. Do not hide consequential uncertainty in an appendix
or imply that a policy update alone resolves a code or checking gap.

Before concluding, reconcile the full requested coverage in the assessment, including material
requirement groups and their interactions. Report the supported baseline choices, consequential gaps,
decisions and limits the reader needs, not a catalogue of every screened rule, component or check.
State material unassessed scope and distinguish deeper investigation from inventory or metadata checks.
Keep obligations separate from proposals and retained results separate from fresh runs. Preserve
source-revision traceability without repeating shared context or creating a second deliverable.

When recommending local standards adoption, finish the presentation with the
[explicit confirmation step](references/update-repo-standards.md#confirm-proposed-adoption).
Keep unconfirmed choices as proposals, including when policy authoring or selection was delegated.

Before handing findings to policy authoring, confirm that supported baseline candidates and material
gaps were both considered. A low-disruption shortlist, successful existing suite or closure of earlier
findings does not establish comparison completeness. Missing material comparison remains unfinished
assessment. Reuse adequate assessment. Refresh material changes in sources, repository behaviour, scope, or
evidence instead of repeating the assessment merely to record an accepted selection.

Claim no changes are needed only when compliance and maintainability inspection support that conclusion
within the assessed scope. A focused structural review need not establish unrelated conformance and
must not imply it did. No finding count is required.

Explain decisions needed to interpret or act on the recommendations without preparing an implementation
brief. For unsettled business meaning or technical contracts, identify the question, the accepted sources,
the person or role who can decide, and the conclusions that depend on the answer. For consequential
uncertainty, compare credible explanations and name the smallest permitted check that could change the
recommendation. Continue independent assessment work while leaving dependent conclusions unresolved.
This assessment neither accepts a proposal nor supersedes an accepted design.

When selected findings are taken forward, pass the intended outcomes, governing sources, affected scope,
constraints to preserve, evidence and its limits, unresolved decisions, and the next justified action to
the user's implementation workflow. Reuse its existing task record and permissions. Selection alone does
not authorize implementation. The active lead retains planning, continuity, review and delivery.

Return recommendations without starting implementation. Existing authorisation permits independent
repairs through the active workflow; it does not confirm newly proposed standards adoption. Keep the
existing task record and checkpoint; this skill creates neither a second plan nor another coordinator.
