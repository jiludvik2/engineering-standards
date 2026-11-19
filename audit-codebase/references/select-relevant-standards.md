# Select relevant standards

These portable standards are bundled with `audit-codebase`. For ordinary implementation, read this selector directly without invoking the assessment skill.

## Source and use

This library was moved from `codex/standards` in the dotfiles repository at revision `ac5e966298db548bb5356b3073739060a95ed2f2`. The current area identifiers preserve their source conditions; the [legacy map](legacy-ids.md) translates earlier identifiers and method headings. Historical revisions retain their original identifiers and paths. The maintained source is now this skill bundle. Cite the bundle repository revision for a new adoption. The origin revision records migration provenance, not the revision of later bundle changes.

## Applicability

This library supplies requirements for repository-level adoption. Repository `AGENTS.md` identifies the adopted requirements, source revision, scope, exceptions, and any agreed transition, directly or by referencing existing accepted policy. Explicit user instructions may also select requirements for a task before that policy is recorded. User instructions and archive exclusions remain in force.

Installation, a library path, skill invocation, reading, or assessment alone does not adopt these standards. An instruction to follow a specified standard does. Incomplete adoption metadata limits dependent conclusions without cancelling existing obligations. Follow the selected source revision rather than substituting the installed latest copy. If it is unavailable, leave dependent conclusions unverified and continue independent work. Existing obligations remain binding without shared adoption. Conditions in each selected requirement remain part of that requirement when cited on its own.

In an existing repository:

- Changes follow established tools, commands, and standards. Existing required checks remain in force.
- Safeguards for changed behaviour remain within the authorised task. A feature task does not require repository-wide adoption.
- Changes to the established framework, checker, package manager, source language, or required checking policy need the user's specific request.
- New repository-wide requirements, such as a required command or verification system, need requested adoption.

A repository may contain independently installed or deployed components. Establish which components, shared dependencies, and cross-component contracts each requirement governs. Sharing a Git repository does not by itself require one application, toolchain, or verification command. Preserve adopted repository-wide requirements and required cross-component checks.

For new repositories, establish the accepted baseline in repository `AGENTS.md`. When selected, [development defaults](#development-default-conditions) define baseline and additional production requirements under their language, purpose, spike, and production conditions. Creating a repository does not itself adopt those requirements.

An audit may compare a repository with these standards as adoption candidates. An unmet adopted requirement is distinct from an unadopted recommendation. Adoption decisions consider benefit, alternatives, migration cost, and agreed transition or exceptions. Once adopted, requirements apply within those conditions without discretionary opt-outs for individual changes.

### Artifact roles within the selected scope

Within an adopted or explicitly instructed scope, use an artifact's role and supported context to select relevant requirements. These defaults do not adopt the library, expand the assessment boundary, or narrow an existing adoption decision. Explicit user instructions, accepted local scope decisions, and each requirement's conditions prevail. Names, extensions, directory locations, and executability alone do not establish a role. Clarify unknown roles before drawing dependent conclusions.

The subject of a conformance assessment is the implementation, configuration, or instruction judged against a requirement. Supporting evidence helps establish a claim about that subject. Inspecting or executing supporting evidence does not make every artifact it contains a conformance subject.

| Artifact role | Default treatment within the selected scope |
|---|---|
| Supported applications, libraries, services, and maintained developer tools | Assess relevant engineering outcomes and supported contracts, including for tools that are not production applications. A verification tool offered as the supported product can itself be an implementation subject. |
| Operative runtime, build, dependency, checker, and CI configuration | Assess relevant requirements for the behaviour, integration, selection, and enforcement the configuration controls. Configuration is not exempt because it is not application source. |
| Tests and verification helpers | Assess their claimed verification function and credibility as evidence. Do not apply every application architecture or persistence requirement to embedded samples. |
| Evaluation targets, fixtures, illustrative or reference applications, and intentionally invalid examples | Treat these as supporting material by default. Do not standardise their internals or correct deliberate defects merely because they execute. Assess the claim they support and relevant connections to the subject. |
| Generated or third-party internals | Do not treat these as authored implementation by default. Relevant integration, configuration, generation rules, and delivered-artifact contracts remain assessable. |
| Skills, documentation, and agent instructions | Assess applicable instructional and documentation requirements. Quoted or embedded examples do not automatically become supported applications. |

Apply the selected boundary to compliance findings, adoption proposals, and optional maintainability recommendations. Calling an internal refactor optional does not bring an excluded artifact into scope. Role changes or relocation alone do not override accepted scope decisions. Promotion to a supported product or shared library needs an explicit scope decision where the existing decision excludes it.

Conformance scope and permission to inspect or execute are separate decisions. Apply each exclusion's actual terms. A local exclusion from standards assessment may still allow relevant verification execution. A prohibition on executing retired archived implementations remains effective through callers, tests, and wrappers. Required checks retain their existing coverage. Report what supporting material cannot establish without recommending excluded internal repairs. Leave the subject's claim unverified only when other permitted evidence does not establish it. Independent evidence does not turn a failed or unavailable required check into a pass.

The adopted standards apply together where relevant. They do not require every mechanism or verification layer on every change. Additional infrastructure needs a demonstrated purpose and task authorisation. The standards do not mandate daily maintenance, cloud execution, multiple agents, formal verification, or a universal application framework.

The active workflow governs skill selection, review, delivery, and permissions. These documents grant no permission to standardise a repository, add tools, deploy, or merge. Applicability rules bind both audits and implementation. They are not numbered codebase properties.

## Reference types

Identifiers express subject and role. `AREA-R01` names a requirement on the supported system or facility. `AREA-A01` names a required action for the developer or agent under its stated trigger. `AREA-M01` names an implementation or assessment method, including mechanisms and evidence limits. Area names identify the protected outcome, not the mechanism's filename. VERIFY contains the general verification requirements, actions, and methods; topic-specific verification remains with its owning area.

Citations identify the provision ID, owning document and selected source revision. Allocate identifiers independently within each area and type, initially in logical reading order. Append new numbers thereafter; do not renumber existing provisions to restore display order. Preserve an identifier’s identity, scope and meaning when wording is clarified or content moves. Retired identifiers are not reused.

The Verification consolidation reallocated the former checking and verification areas' unused identifiers together. Historical citations retain their selected source revision. Further additions follow the append-only allocation above.

Requirement documents group required properties by topic. Each requirement has an ID heading, its required outcome, and an `Enforcement and verification:` link to precise supporting methods. Read the document and group applicability with the clause; conditions remain part of it when cited alone. `Related requirements:` identifies rules affecting interpretation. `Required actions, when triggered:` links conditional contributor duties. These supporting links do not add obligations, adopt tools, or trigger execution merely because a requirement is being assessed.

Actions and methods are kept together by subject in `actions-and-methods/`; their identifiers distinguish required actions from descriptive methods. Methods explain protection mechanisms, evidence, and remaining judgment without prescribing one automated solution for every requirement. Standalone worked illustrations remain under `examples/` and do not prescribe application templates or commands to run.

Keep short illustrations, evidence-selection tables, and configuration recipes beside the action, method, or procedural step they explain. Use `examples/` when an illustration forms an independently useful worked scenario with its own assumptions and progression. Link that scenario from the relevant method at the point of need, and link back to the method or governing requirements.

For substantial examples, make clear the governing requirement or assumed scenario, the mechanism or distinction demonstrated, which choices are illustrative, and important limitations. Where execution is offered, include the prerequisites, expected results, and what those results establish. These are content expectations, not mandatory headings or a fixed template. In configuration recipes, distinguish settings prescribed by an applicable requirement from adaptable integration details; illustrative syntax does not make required settings optional.

Package requirements name a technology-independent capability in the provision title and prescribe the package that provides it in the text. Capability labels explain the package's role; they do not make a prescribed package optional or authorise substitution. Each provision retains its stated applicability and any explicit default or per-repository choice.

The [task lookup](#find-guidance-for-the-task) remains the only complete selection route. Semantic references identify governing rules or supporting explanation. Read a linked source when needed to apply the selected clause, without recursively loading every citation or restarting selection. Missing links do not exempt otherwise applicable requirements. The [legacy map](legacy-ids.md) is a translation aid, not another router.

## Practice applicability

Read selected actions with their conditions. Their location beside methods does not make them optional. Setup actions retain their new-repository, spike, purpose, and promotion conditions. Apply an action only when its stated task or condition occurs.

These actions authorise no new required checks, tool migrations, new records, extra review rounds, or broader scope. A verification gap limits a claim and does not establish an implementation failure. The active workflow coordinates work, permissions, review, and delivery.

## Development-default conditions

Select setup requirements only within the [adopted or explicitly instructed scope](#applicability).
The [reference types](#reference-types) distinguish required facilities from contributor actions.
Keep each requirement's conditions when citing it on its own.

### Repository setup scope

Selected defaults retain their language, purpose, spike and production conditions. Existing
repositories preserve established tools unless adoption is requested. Creating a repository,
including a spike, does not adopt this library.

When adopted, production requirements apply to production code in new repositories and to a new spike repository when promoted to production. Follow the accepted promotion scope and transition. Do not waive adopted requirements for an individual promotion. A bounded spike does not require full production CI or a document suite solely to answer its question.

Contributor actions are [SETUP-A01](actions-and-methods/setup.md#setup-a01) for establishing the selected baseline during repository setup and [SETUP-A02](actions-and-methods/setup.md#setup-a02) for meeting adopted production requirements before promotion.

## Requirement areas

Select the relevant subject groups within accepted scope. This index locates properties. The task table below selects actions and methods.

VERIFY owns general evidence credibility, checking scope, repeatability, non-rewriting check execution, failure propagation, gate enforcement, and verification actions and methods. Topic areas own their specific verification obligations, such as migration recovery or communication compatibility, and reference these general properties. Classify by the distinct outcome a clause requires and its intended applicability, rather than its current file, illustrative examples, or lifecycle heading alone. New-repository minimum demonstrations and purpose-specific setup choices belong with setup requirements.

| Subject | Required properties |
|---|---|
| Design and enforceable boundaries | [DESIGN](requirements/design.md) |
| Domain operations and valid values | [DOMAIN](requirements/domain.md) |
| Persistence and recovery | [DATA](requirements/data.md) |
| Component communication | [COMM](requirements/communication.md) |
| Verification | [VERIFY](requirements/verification.md) |
| Runtime operation and observability | [OPS](requirements/operations.md) |
| Repository documentation | [DOCS](requirements/documentation.md) |
| Agent instructions | [AGENT](requirements/agent-instructions.md) |
| Repository setup and dependency safeguards | [SETUP](requirements/setup.md) |
| Python | [PY](requirements/technology.md#python) |
| JavaScript | [JS](requirements/technology.md#javascript) |
| React | [REACT](requirements/technology.md#react) |

## Select components and technology

Establish purpose and accepted scope per component before selecting a language or framework. A repository can contain a Python API, a React frontend, and a verification tool with different roles and lifecycle conditions. Technology tags are `technology-neutral`, `python`, `javascript`, and `react`. A tag describes the component to which a requirement applies. It is not a repository-wide fact. Purpose-based framework selection precedes technology choice. Do not select a framework merely because a language is present.

For each component, establish its technology, activity, lifecycle, purpose, and affected concerns in working context. Technology can be undecided. Activity includes assessment or implementation. Lifecycle includes a bounded spike, production, or promotion. Purpose includes a frontend, API, library, or tool. Select affected concerns from the task table below. Reuse existing evidence rather than creating a metadata registry.

If no technology group covers a component, use relevant technology-neutral groups and accepted local
technology rules. Do not infer required tools from an unrelated language group.

Read technology-neutral requirements and the relevant technology groups first. Activity, lifecycle, purpose, and concern refine that selection and check its completeness. They are not hard AND filters that exclude a relevant requirement. Unknown facts require investigation or a stated limit, rather than an invented classification. Broad assessment covers all material applicable groups and their interactions.

| Component or condition | Requirement groups |
|---|---|
| `technology-neutral`: any technology | [Relevant area properties](#requirement-areas). Select relevant outcome groups; their conditions remain binding. |
| Accepted new-repository baseline, including a bounded spike | [Repository setup and focused demonstration](requirements/setup.md#start-a-new-repository), [non-rewriting checks, VERIFY-R06](requirements/verification.md#verify-r06), plus applicable language groups. Existing repositories retain established tools unless adoption is requested. |
| Production code in a new repository, or promotion of a new spike | [Shared production conditions](#development-default-conditions), [production input validation](requirements/domain.md#prepare-production-code-in-a-new-repository), [production lock enforcement and browser checks](requirements/setup.md#prepare-production-code-in-a-new-repository), and [operational guidance](requirements/operations.md#prepare-production-code-in-a-new-repository), applicable [Python production checks](requirements/technology.md#python-production-checking) or [React checks](requirements/technology.md#react-production-checking), and [promotion procedures](actions-and-methods/setup.md#create-or-promote-a-repository). Load target production conditions before changing the phase. |
| New application frontend, including before its language or framework is chosen | [Frontend selection, REACT-R07](requirements/technology.md#react-r07), then [conditional Vite default, REACT-R08](requirements/technology.md#react-r08), under accepted new-repository setup. Determine rendering and API context before applying Vite. |
| Python web API purpose under accepted language and setup choices | [Python web API tools, PY-R07 through PY-R10](requirements/technology.md#python-web-apis). A generic API purpose alone does not choose Python. |
| `python`: Python | [Python setup and checks](requirements/technology.md#python). Select the web API group only for that purpose. |
| `javascript` or `react`: JavaScript tooling or React frontend | [JavaScript tooling](requirements/technology.md#javascript) and [React requirements](requirements/technology.md#react), retaining React production and Vite conditions. |
| Browser verification, website collection, or database selection in a new repository | [Browser and collection tools](requirements/setup.md#select-tools-for-a-new-repository) and [database selection](requirements/data.md#select-tools-for-a-new-repository). These do not select the agent's own research tools. |

## Find guidance for the task

This is the single task lookup for the bundled library. Ordinary implementation selects requirements,
actions and methods here without loading or invoking the assessment skill. Assessment
rows lead to the complete assessment in `SKILL.md`; they do not apply to implementation alone.
Selection identifies relevant material. It does not adopt that material.

Select what to read in this order:

1. For the selected task, establish [applicability](#applicability), [reference types](#reference-types), [component and technology selection](#select-components-and-technology), and [development-default conditions](#development-default-conditions) where setup requirements apply.
2. Select every row whose trigger matches the task within the adopted or explicitly instructed scope. For assessment of unadopted candidates, use the rows as comparison guidance. Combine rows when the task crosses concerns.
3. Locate the selected sections by heading, then retrieve their line ranges with enclosing applicability. Use each selected requirement's enforcement and verification links to find the relevant mechanisms, evidence, and limits. Read [practice applicability](#practice-applicability) with each selected action; a link does not satisfy its trigger.

Read a whole catalog, procedure group, or concern file only when the selected scope needs all of it. Narrow retrieval reduces context, never required checking coverage. Before delivery, load every applicable [Verify and deliver action](actions-and-methods/verification.md#verify-and-deliver), including its relevant-revision conditions, and preserve unconditional repository-wide and cross-component checks. Optional examples and specialist tools remain optional under their stated conditions.

The selected requirement, procedure or concern section answers the actual question. Read a linked
source when its content is needed to interpret or apply that section, rather than recursively reading
every citation or backlink. Semantic citations identify governing rules or supporting explanation;
they do not restart selection or invoke an assessment. Do not reload this selector for every leaf.
When scope or delivery phase changes, return here for additional applicable material. Previously
selected guidance remains in force where relevant. Optional examples remain optional.

| Task or trigger | Requirements and actions | Methods |
|---|---|---|
| Assess compliance with selected standards | Use the [assessment workflow](../SKILL.md#1-establish-scope-and-standards) with selected area requirements and applicable setup groups. Assess contributor actions only where work evidence is in scope. | Select the relevant concern rows below, including their local assessment methods. |
| Broad codebase assessment or standards audit | Follow the complete [assessment workflow](../SKILL.md#1-establish-scope-and-standards). Compare all material adopted area requirements and applicable setup groups with configured shared candidates, distinguishing obligations from proposals. | Select all material concern sections below and assess their interactions, including [structural improvements](actions-and-methods/design.md#design-m01). |
| Implement or change safeguards, including affected rules and entry points | [Safeguard actions, including conditional static-enforcement preparation](actions-and-methods/verification.md#implement-or-change-safeguards), and [persistence verification, DATA-A01](actions-and-methods/data.md#verify-persistence-guarantees). | Relevant concern rows below. |
| Implement, change, or assess a business operation or its callers | [Operation ownership requirements](requirements/domain.md#operation-ownership) and applicable [safeguard procedures](actions-and-methods/verification.md#implement-or-change-safeguards), including [persistence verification](actions-and-methods/data.md#verify-persistence-guarantees). | [Operation ownership and atomic scope assessment](actions-and-methods/domain.md#domain-m01). |
| Implement, change, or assess domain values, validation, or states | [Domain values and validation](requirements/domain.md#domain-values-and-validation), [write-time eligibility](requirements/data.md#data-r04), and applicable [safeguard procedures](actions-and-methods/verification.md#implement-or-change-safeguards), including [persistence verification](actions-and-methods/data.md#verify-persistence-guarantees). | [Values, states, input validation, and assessment](actions-and-methods/domain.md#domain-m03). |
| Choose, change, or assess module responsibilities, public interfaces, or dependency relationships and construction | [Operation ownership requirements](requirements/domain.md#operation-ownership), [traceable protection, VERIFY-R01](requirements/verification.md#verify-r01), [enforceable protection, DESIGN-R02](requirements/design.md#design-r02). Select applicable [structural comparison and enforcement](actions-and-methods/design.md#compare-structural-alternatives-and-enforce-constraints), [recurring-mistake assessment](actions-and-methods/design.md#assess-recurring-mistakes), and [protection and review obligations](actions-and-methods/verification.md#preserve-protection-and-review-obligations). Apply DESIGN-A02 when consequential and [DESIGN-A03](actions-and-methods/design.md#design-a03) for implementation changes. | [Responsibilities and dependency construction](actions-and-methods/design.md#design-m05), [dependency checks](actions-and-methods/design.md#design-m02), and [choosing safeguards and enforceability assessment](actions-and-methods/design.md#design-m03). |
| Implement, change, or assess stored state, concurrency, or retries | [Persistent updates](requirements/data.md#persistent-updates), [retries and duplicate handling](requirements/data.md#retries-and-duplicate-handling) and [uncertain external outcomes](requirements/communication.md#comm-r01), and applicable [safeguard procedures](actions-and-methods/verification.md#implement-or-change-safeguards), including [persistence verification, DATA-A01](actions-and-methods/data.md#verify-persistence-guarantees). | [Persistence mechanisms and assessment](actions-and-methods/data.md#data-m01). The [complete-a-job example](examples/complete-a-job.md) is optional. |
| Implement, change, or assess stored representations, migrations, upgrades, or supported rollback | [Persistent-data evolution, DATA-R06](requirements/data.md#data-r06), applicable [safeguard procedures](actions-and-methods/verification.md#implement-or-change-safeguards), including [database persistence verification, DATA-A01](actions-and-methods/data.md#verify-persistence-guarantees). Assessment alone does not trigger VERIFY-A10 execution. | [Data evolution and bounded upgrade assessment](actions-and-methods/data.md#data-m04). Include populated supported earlier data and interruption recovery. |
| Implement, change, or assess recovery of important persistent data | [Important-data recovery, DATA-R07](requirements/data.md#data-r07) and applicable [safeguard procedures](actions-and-methods/verification.md#implement-or-change-safeguards), including [persistence verification](actions-and-methods/data.md#verify-persistence-guarantees). Apply VERIFY-A10 when the task requires consumer-facing execution. Assessment alone authorizes no restore or production exercise. | [Recovery needs, mechanisms, and bounded assessment](actions-and-methods/data.md#data-m06). |
| Implement, change, or assess unattended consequential production work or its failure detection and response | [Detection and response, OPS-R02](requirements/operations.md#ops-r02), [diagnostics, OPS-R01](requirements/operations.md#ops-r01), and applicable [safeguard procedures](actions-and-methods/verification.md#implement-or-change-safeguards), including [persistence verification](actions-and-methods/data.md#verify-persistence-guarantees). Apply VERIFY-A10 when consumer-facing execution is required. Assessment alone does not trigger execution or production probes. | [Unattended failure detection and response assessment](actions-and-methods/operations.md#ops-m03). |
| Implement, change, or assess component communication, a producer or consumer, a communication protocol or schema, or supported version combinations | [Communication contracts, COMM-R02 and COMM-R03](requirements/communication.md#communication-contracts), applicable [retry requirements](requirements/data.md#retries-and-duplicate-handling) and [uncertain external outcomes](requirements/communication.md#comm-r01), [credible checks, VERIFY-R04](requirements/verification.md#verify-r04), [critical workflows, VERIFY-R12](requirements/verification.md#verify-r12), and [diagnostics, OPS-R01](requirements/operations.md#ops-r01). Apply [VERIFY-A03](actions-and-methods/verification.md#verify-a03) and [VERIFY-A04](actions-and-methods/verification.md#verify-a04) under their safeguard conditions. Assessment alone does not trigger VERIFY-A10 execution. | [Component communication](actions-and-methods/communication.md), including synchronous outcomes, asynchronous delivery, evolution, and bounded assessment. Select permitted evidence for the actual claim. |
| Introduce, change, or assess an automated safeguard, checker configuration, discovery, suppression, required-check command or wrapper, or dependency restriction | [Check scope and credibility](requirements/verification.md#check-scope-and-credibility), [non-rewriting execution, VERIFY-R06](requirements/verification.md#verify-r06), [authoritative commands, VERIFY-R10](requirements/verification.md#verify-r10), [enforceable protection](requirements/design.md#design-r02), and applicable [safeguard procedures](actions-and-methods/verification.md#implement-or-change-safeguards), including [persistence verification](actions-and-methods/data.md#verify-persistence-guarantees). | [Check effectiveness](actions-and-methods/verification.md#verify-m01), [effective configuration and coverage](actions-and-methods/verification.md#verify-m02), applicable [Python](actions-and-methods/technology.md#py-m02) or [React static checking](actions-and-methods/technology.md#react-m02), [command failure propagation](actions-and-methods/verification.md#verify-m03), and, for restrictions, [dependency checks](actions-and-methods/design.md#design-m02). The [Python configuration](examples/submit-order-in-python.md#configure-the-example-environment) is optional. |
| Change or assess dependency declarations or lockfiles | Applicable [SETUP-R01](requirements/setup.md#setup-r01), [SETUP-R02](requirements/setup.md#setup-r02), and production [SETUP-R05](requirements/setup.md#setup-r05), plus applicable [safeguard procedures](actions-and-methods/verification.md#implement-or-change-safeguards), including [persistence verification](actions-and-methods/data.md#verify-persistence-guarantees). Preserve existing-repository adoption limits. | [Lockfile mechanisms](actions-and-methods/setup.md#setup-m01). |
| Change or assess source-control credential safeguards | Applicable [SETUP-R04](requirements/setup.md#setup-r04) and applicable [safeguard procedures](actions-and-methods/verification.md#implement-or-change-safeguards), including [persistence verification](actions-and-methods/data.md#verify-persistence-guarantees). Preserve existing-repository adoption limits. | [Credential detection](actions-and-methods/setup.md#setup-m02). |
| Introduce, materially change, or explicitly audit a CI gate or protection settings | [CI and merge enforcement](requirements/verification.md#ci-and-merge-enforcement) and [gate procedure, VERIFY-A08](actions-and-methods/verification.md#introduce-change-or-audit-gates). | [Local execution and CI enforcement](actions-and-methods/verification.md#verify-m03). |
| Verify changed behaviour through the consumer interface | [Verification facilities](requirements/verification.md#verification-facilities) and applicable [diagnostics and detection](requirements/operations.md#runtime-diagnostics-and-detection) and [consumer verification, VERIFY-A10](actions-and-methods/verification.md#verify-a10), plus applicable delivery procedures. | [Consumer-facing verification](actions-and-methods/verification.md#verify-m05) and [verification reuse](actions-and-methods/verification.md#verify-m06). |
| Assess existing verification facilities or diagnostics | [Verification facilities](requirements/verification.md#verification-facilities) and applicable [diagnostics and detection](requirements/operations.md#runtime-diagnostics-and-detection). Inspect procedure evidence only if it is in scope. An assessment alone does not trigger VERIFY-A10 execution. | Select the relevant [consumer-facing verification](actions-and-methods/verification.md#verify-m05), [diagnostic](actions-and-methods/operations.md#ops-m02), and [detection](actions-and-methods/operations.md#ops-m03) methods. Choose permitted evidence for the assessment question. |
| Deliver an implemented change | [Verify and deliver, VERIFY-A09 through VERIFY-A12](actions-and-methods/verification.md#verify-and-deliver), with each entry's conditions intact, including relevant-revision evidence. | [Evidence credibility and limits](actions-and-methods/verification.md#verify-m01) and relevant verification guidance. Required delivery coverage remains intact. |
| Report an assessment or explanation, or retain existing task evidence | [Report results, VERIFY-A11](actions-and-methods/verification.md#verify-a11), and [retain existing evidence, VERIFY-A12](actions-and-methods/verification.md#verify-a12). Reporting or retaining evidence alone does not trigger delivery or consumer execution. | [Evidence limits](actions-and-methods/verification.md#verify-m01). Apply any independent execution or delivery trigger separately. |
| Ship a change | [Documentation action](actions-and-methods/documentation.md#docs-a01) and applicable [agent instruction action](actions-and-methods/agent-instructions.md#agent-a01), plus applicable [delivery procedures](actions-and-methods/verification.md#verify-and-deliver). | [README assessment during shipping](actions-and-methods/documentation.md#docs-m01), before independent review and final verification supporting landing. |
| Choose among safeguards or assess a structural weakness | Relevant area requirements and applicable [structural comparison and enforcement](actions-and-methods/design.md#compare-structural-alternatives-and-enforce-constraints), [recurring-mistake assessment](actions-and-methods/design.md#assess-recurring-mistakes), and [protection and review obligations](actions-and-methods/verification.md#preserve-protection-and-review-obligations). | [Choosing safeguards and enforceability assessment](actions-and-methods/design.md#design-m03) and [structural improvements](actions-and-methods/design.md#design-m01). |
| Propose a consequential structural change, consolidate code or tests, or respond to review | [Structural comparison, DESIGN-A02](actions-and-methods/design.md#design-a02), [recurring-mistake assessment, DESIGN-A01](actions-and-methods/design.md#design-a01), and [protection and review obligations, VERIFY-A06 and VERIFY-A07](actions-and-methods/verification.md#preserve-protection-and-review-obligations). | [Review and remaining judgment](actions-and-methods/design.md#design-m06) and the affected concern sections. |
| Change or assess repository documentation or its supported usage | [Documentation requirements](requirements/documentation.md) and [documentation action](actions-and-methods/documentation.md#docs-a01). | [Documentation review](actions-and-methods/documentation.md#docs-m03), including verification of guidance. |
| Change or assess agent instructions or their supported usage | [Agent instruction requirements](requirements/agent-instructions.md) and [agent instruction action](actions-and-methods/agent-instructions.md#agent-a01). | [Agent instruction review](actions-and-methods/agent-instructions.md#agent-m02). |
| Create, substantially revise, or review a README | Applicable [DOCS-R02](requirements/documentation.md#docs-r02) and [DOCS-A01](actions-and-methods/documentation.md#docs-a01). | Apply the local [repository guidance](actions-and-methods/documentation.md#docs-m02). Keep reviews read-only. |
| Create, update, or review a skill or its workflow resources | Applicable [AGENT-R01](requirements/agent-instructions.md#agent-r01) and [AGENT-A01](actions-and-methods/agent-instructions.md#agent-a01). | Use the local [instruction review criteria](actions-and-methods/agent-instructions.md#agent-m01) and appropriate available platform validation. Reviews remain read-only. |
| Create a repository, run a bounded new-repository spike, promote a new spike, or select new-repository retrieval or infrastructure | Selected [creation and promotion procedures](actions-and-methods/setup.md#create-or-promote-a-repository) and [development defaults](#development-default-conditions) under accepted setup and adoption decisions, with their language, purpose, and production conditions. Repository creation alone adopts neither. | [Python command methods](actions-and-methods/technology.md#py-m01) and [frontend rendering](actions-and-methods/technology.md#react-m01) and [lockfile mechanisms](actions-and-methods/setup.md#setup-m01) where relevant, plus concern rows selected by the work. |
