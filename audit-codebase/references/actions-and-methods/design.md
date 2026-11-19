# Design and enforceable boundaries actions and methods

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

The optional [Python example](../examples/submit-order-in-python.md#find-the-relevant-section) illustrates mechanisms and configuration. Reading it does not require building or executing it.

## Design and enforceable boundaries actions

### Assess recurring mistakes

<a id="wp-014"></a>
<a id="assess-recurring-mistakes"></a>
<a id="design-a01"></a>
#### DESIGN-A01. Assess recurring mistake classes

When review reveals a recurring mistake, assess whether ownership, interfaces, types, or checks can prevent its class. Use the active correction workflow within its authorised scope.

### Compare structural alternatives and enforce constraints

<a id="wp-021"></a>
<a id="compare-structural-alternatives-and-enforce-constraints"></a>
<a id="design-a02"></a>
#### DESIGN-A02. Compare consequential structural alternatives

When proposing a consequential change to module responsibilities, interfaces, or dependencies, compare the strongest feasible alternative. Include retaining the current design where appropriate. Identify the concrete caller or maintenance burden addressed. State the contracts and distinct test protections to preserve, and the decisive tradeoff. Use the existing task or review record when one exists. Otherwise include the reasoning in the proposal or response. No separate document is required.

<a id="wp-023"></a>
<a id="design-a03"></a>
#### DESIGN-A03. Enforce affected architecture constraints

When changing module responsibilities, public interfaces, dependency relationships, or concrete dependency construction, identify the affected constraints and their governing adopted standards, contracts, or requirements accepted for the task. Establish permitted access to implementation details, dependency directions, and concrete construction sites where relevant.

Inspect existing enforcement and close reliably enforceable gaps within the authorised implementation scope. Apply [VERIFY-A03](verification.md#verify-a03), including its allowances for existing checks, retained evidence, and bounded executable examples. New tools or changes to required checking policy still need requested adoption in an existing repository, even when suitable tooling is already installed.

Report enforced constraints, relevant bypasses and limits, adoption needs, and remaining review judgments in the existing task or review record, or in the result if no record exists. No separate architecture document or registry is required. Read-only assessments identify gaps and recommendations without authorising implementation.


## Methods

<a id="design-m01"></a>
<a id="structural-improvements"></a>
### DESIGN-M01. Structural improvements

Consider weaknesses demonstrated by actual usage or planned work. A past incident is not a prerequisite.

For a requested proactive assessment, use `audit-codebase` within the active workflow's scope and stopping criteria. This does not require installing that skill in every repository.

<a id="design-m02"></a>
<a id="dependency-checks"></a>
### DESIGN-M02. Dependency checks

**Supports:** [DESIGN-R02](../requirements/design.md#design-r02), [DESIGN-R01](../requirements/design.md#design-r01).

When a dependency restriction protects an important rule, state the permitted source relationships and select a suitable existing check.
Adding a tool or changing required checking policy in an existing repository needs requested adoption, even when suitable tooling is already installed. An import checker is not mandatory for every project.

Visibility and export controls or private-import restrictions can protect implementation details. Import checks can enforce dependency direction and restrict concrete dependency imports. Syntax or call analysis can restrict construction to accepted setup sites where it distinguishes violations reliably. Narrow consumer-owned typed interfaces or callables can restrict available capabilities. Type compatibility does not establish meaningful abstraction quality.

Cover external dependencies separately when an internal layer contract would not detect them.
Classify existing modules before enabling exhaustive layer coverage. Define cross-feature restrictions explicitly; checking layers within features does not establish those restrictions.
Permit legitimate delegation through the owning operation while rejecting the prohibited bypass.

Import analysis catches the dependencies it models, not every semantic or dynamic bypass. It does not restrict methods on injected objects.
If other processes write directly to storage, application conventions cannot constrain them. Use storage constraints or narrower permissions where necessary.

For a complete internal layer contract, see the optional [Python configuration](../examples/submit-order-in-python.md#configure-the-example-environment).
When [VERIFY-A03](verification.md#verify-a03) applies, demonstrate the restriction with a representative forbidden import and valid control.
The linked [Python probes](../examples/submit-order-in-python.md#confirm-that-the-safeguards-reject-mistakes) are optional examples.

<a id="design-m03"></a>
<a id="choosing-safeguards"></a>
### DESIGN-M03. Choosing safeguards

Prefer ownership and interfaces that remove invalid paths, then types and invariants, then automated checks. Keep instructions for remaining judgment. This is a preference, not a required sequence or a separate codebase property.

Choose the smallest safeguard that meets the accepted need. A useful test does not require an architecture refactor first. Extract shared commands or libraries for demonstrated repetition. Compare practical alternatives without attempting to prove a globally optimal design.

Add service layers, architecture linting, custom controls, or formal verification only for a concrete need within the authorised task. This guidance does not authorise standardisation.

<a id="design-m04"></a>
<a id="assess-whether-a-rule-can-be-enforced"></a>
### DESIGN-M04. Assess whether a rule can be enforced

For [DESIGN-R02](../requirements/design.md#design-r02), judge reliable enforcement within the supported paths and authorised scope:

1. State the prohibited behaviour, legitimate alternatives, and harm the rule prevents. Establish these from accepted rules rather than a preferred code pattern.
2. Identify the information and control available to the production code or checker. Include relevant alternate callers, dynamic behaviour, and other writers.
3. Assess whether the mechanism can distinguish the violation from legitimate behaviour. Examine both a prohibited case and a valid control.
4. Trace relevant bypasses and determine what the mechanism actually prevents or detects. Keep decisions that require unavailable business knowledge explicit.
5. Distinguish absent enforceable protection from an unproven mechanism or unresolved rule. Use existing evidence or a permitted focused probe to resolve material uncertainty.

For example, an import restriction must allow delegation through the owning operation while rejecting a supported bypass.
A text match that rejects both establishes neither that distinction nor complete protection from dynamic calls.
Do not infer that a rule is unenforceable because no checker is installed, or that a new required tool is authorised because enforcement is possible.
Report adoption needs and evidence limits separately from the requirement's applicability.

<a id="design-m05"></a>
<a id="responsibilities-and-dependency-construction"></a>
### DESIGN-M05. Responsibilities and dependency construction

**Supports:** [DOMAIN-R01](../requirements/domain.md#domain-r01), [DOMAIN-R02](../requirements/domain.md#domain-r02), [VERIFY-R01](../requirements/verification.md#verify-r01), [DESIGN-R02](../requirements/design.md#design-r02).

Keep domain meaning, calculations, and local invariants with their owning policy. Let application operations own workflow sequencing and coordinated updates.
Put concrete database, file, and provider access in adapters where that separation makes changes or verification clearer.
Keep HTTP or CLI parsing and presentation in entry points.
Use recognisable feature names and fewer modules when fewer responsibilities exist. The example's module names are not a universal layout.

Judge an interface by what callers must understand: ordering, invariants, errors, configuration
and resource handling, not its line count or number of methods. Ask whether removing a module
eliminates work or makes each caller reproduce it. Remove indirection that owns no useful work;
preserve or improve encapsulation when callers would otherwise reconstruct that work.

Consider consolidating in-process modules when they serve one domain responsibility and reduce
what callers must know. A shared process, database or provider alone is insufficient. Preserve
distinct meanings, ownership, lifecycles and security obligations. Fewer files are not an improvement
if complexity merely moves into a larger module.

Name the actual responsibility and interaction rather than using "service", "component" or
"boundary" as generic labels. Keep established technical terms where they identify a real process,
deployment or trust distinction. Preserve exact identifiers and accepted meanings; this advice
does not authorize renaming public symbols or erasing architectural distinctions.

For affected constraints, apply [DESIGN-A03](#design-a03). Visibility controls, explicit exports, or private-import restrictions can hide implementation details. Import restrictions can enforce accepted dependency directions. Select mechanisms through the [dependency checks guidance](#design-m02).

Construct concrete dependencies in an identifiable setup function when that clarifies ownership and permits useful verification.
Bind dependencies there and pass narrow capabilities to consumers. Avoid hidden mutable clients when explicit construction makes ownership clearer.

Where an interface separates a meaningful responsibility, define it near the consumer policy that needs it. Narrow typed interfaces or callables can limit the capabilities available to that consumer.
Check an implementation through a typed assignment or call during setup. In Python, use structural `Protocol` compatibility without artificial inheritance.
Use an ordinary callable type when a named protocol adds no useful distinction. Type checking establishes compatibility with the declared interface, not whether the interface represents a meaningful responsibility.
Do not add layers, protocols, or a dependency-injection framework solely to follow an example.
Do not invent a public port or second adapter just to support a test. Preserve useful existing seams
and keep private test access private. Select substitutes and real integration evidence through the
[verification methods](verification.md#verify-m05).
The optional [bootstrap example](../examples/submit-order-in-python.md#dependency-binding) demonstrates dependency binding.

See the optional [consolidation walkthrough](../examples/complete-a-job.md#consolidate-the-owning-operation).
Adapted guidance retains its [attribution and license](../../THIRD-PARTY-NOTICES.md).

<a id="design-m06"></a>
<a id="review-and-remaining-judgment"></a>
### DESIGN-M06. Review and remaining judgment

Focus review on intended behaviour, consequences that checks cannot establish, and improvements to safeguards. Prefer structural correction when it removes an invalid choice economically. Keep prose for remaining judgment. Apply [DESIGN-A01](#design-a01) and [VERIFY-A07](verification.md#verify-a07) to correction and review.
