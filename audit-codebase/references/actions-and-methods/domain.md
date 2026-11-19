# Domain operations and valid values actions and methods

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

## Methods

<a id="domain-m01"></a>
<a id="operation-ownership"></a>
### DOMAIN-M01. Operation ownership

Use this section to implement, change, or assess operation ownership and protection against caller bypasses. See [DOMAIN-R01](../requirements/domain.md#domain-r01) and [DOMAIN-R02](../requirements/domain.md#domain-r02).

Put a business decision, required validation, sequencing, and updates in one complete operation. Routes, workers, and CLI commands call that operation. A shared helper is insufficient if callers still assemble the sequence. Grouping unrelated operations in a general service does not establish ownership.

Where a supplied store or client lets a caller bypass the owning operation, give that caller only the needed operation capability. For example, supply a submission callable instead of a store with `save()`. An allowed import graph does not restrict methods available on an injected object.

For concrete Python code, see the [submission operation and callable interface](../examples/submit-order-in-python.md#submission-operation) and [bootstrap binding](../examples/submit-order-in-python.md#dependency-binding). Python static interfaces constrain ordinary checked usage, not deliberate runtime bypass.

Remove duplicate implementations and unnecessary mutation entry points within scope. Prefer deletion over adding restrictions when it removes the risk economically. If an actual or plausible caller can still bypass a rule, consider a focused import or call restriction. Under [DESIGN-R01](../requirements/design.md#design-r01), it must allow legitimate delegation.

For implementation changes covered by [VERIFY-A04](verification.md#verify-a04), exercise the affected entry points. Keep supported implementations discoverable and remove or identify superseded examples under [DOMAIN-R03](../requirements/domain.md#domain-r03) and [DOCS-R01](../requirements/documentation.md#docs-r01).

<a id="domain-m02"></a>
<a id="assess-operation-ownership-and-atomic-scope"></a>
### DOMAIN-M02. Assess operation ownership and atomic scope

For [DOMAIN-R01](../requirements/domain.md#domain-r01) and [DATA-R01](../requirements/data.md#data-r01), establish the activity independently of its current function or service boundaries:

1. Identify the trigger, caller-visible promise, and conditions for success or rejection.
2. Trace the decisions, record changes, resource transfers, and external effects needed to fulfil that promise across entry points.
3. Determine which changes must succeed together and which may complete later. Identify permitted intermediate states and required recovery from the governing rules.
4. Locate the code that owns the sequence and inspect callers for omitted steps or bypasses.
5. Examine interruption between consequential effects. Compare the resulting durable state and external outcome with the promised behaviour.

For example, a transaction that saves an order does not establish atomic order submission if the promise also requires an inventory reservation.
Conversely, a documented promise that permits later reservation does not require one transaction across both steps.
Report an unclear completion promise before prescribing its transaction boundary. Use the [persistence guidance](data.md#data-m01) to assess the selected mechanism.

<a id="domain-m03"></a>
<a id="values-states-and-invariant-lifetime"></a>
### DOMAIN-M03. Values, states, and invariant lifetime

Use this section to implement, change, or assess domain distinctions, valid states, input validation, or mutation. See [DOMAIN-R04](../requirements/domain.md#domain-r04), [DOMAIN-R05](../requirements/domain.md#domain-r05), and [DOMAIN-R06](../requirements/domain.md#domain-r06).

Use precise signatures, state variants, and validated construction for distinctions that affect correctness. Restrict mutation that could break an invariant, or replace values through validated operations. Shallow immutability does not protect nested mutable collections.

Choose a representation for the distinction that needs protection:

| Need | Select | Limit |
|---|---|---|
| Distinguish identifiers with the same underlying shape | A Python `NewType` or an equivalent checked TypeScript distinction when mistaken interchange is consequential. | Static distinctions do not parse input or establish existence or permission. |
| Group related internal values | A typed dataclass, record, or existing domain type. | Annotations alone do not validate runtime values. |
| Different states require different fields | A union of state variants with exhaustive handling. | The shape does not establish whether a transition is currently permitted. |
| A value must satisfy a local invariant | A validated constructor or existing value type. Restrict changes that could invalidate it. | Construction checks do not protect later unchecked mutation. |
| External data has an unknown shape | The existing runtime validator. In FastAPI, use Pydantic request and response definitions. | Validation does not establish business eligibility or authorisation. |

Keep the repository's checker and conventions. Nominal types for every scalar, Pydantic for every internal value, and a separate domain layer are not universal requirements. This guidance does not require checker migration or TypeScript conversion in existing repositories. Pydantic supports [construction without validation](https://docs.pydantic.dev/latest/concepts/models/#creating-models-without-validation), so a model type alone does not establish validation.

For consequential accepted distinctions and validation boundaries under [DOMAIN-R04](../requirements/domain.md#domain-r04), use supported type, visibility, or call checks where they reliably enforce the protected rule. Check the effective configuration and source coverage under [VERIFY-R02](../requirements/verification.md#verify-r02). Restrict validation-bypassing construction to justified trusted paths when that restriction protects the rule. Permit legitimate trusted construction, including loading already validated values where the contract allows it. Generic naming bans or bans on every cast or construction API do not establish this distinction.

Treat casts and unchecked parsing as assumptions, not runtime validation. Justify validation-bypassing construction at the boundary that supplies the value. Demonstrate affected protection under [VERIFY-A03](verification.md#verify-a03), using the prohibited interchange or bypass and a valid construction or delegation control.
For concrete Python ID parsing and state construction, see the [domain example](../examples/submit-order-in-python.md#order-states).

For [DATA-R04](../requirements/data.md#data-r04), recheck state-dependent eligibility as part of the write. A previously valid object does not establish that the persistent record is still eligible.

<a id="domain-m04"></a>
<a id="assess-valid-states-and-transitions"></a>
### DOMAIN-M04. Assess valid states and transitions

For [DOMAIN-R04](../requirements/domain.md#domain-r04) and [DOMAIN-R06](../requirements/domain.md#domain-r06), establish the rules before judging their representation:

1. Explain what each relevant state means in the activity. Include related fields, owned resources, stored records, and external effects.
2. Derive explicit validity conditions from the governing rules. For each condition, identify its source and any unresolved assumption.
3. Identify permitted transitions, their triggers, preconditions, resulting states, and required effects. Include relevant failure, cancellation, retry, and terminal paths.
4. Challenge the conditions with inconsistent combinations and forbidden transitions. Compare them with valid boundary cases permitted by the other rules.
5. Trace construction, loading, mutation, and persistence paths. Check whether they preserve the conditions and current transition eligibility.

For example, if success promises a stored output, a successful status with a missing output breaks that promise.
Whether a cancelled job may restart depends on its accepted contract. A state name or a test copied from the implementation does not settle that decision.
Distinguish an invalid representation, an impermissible transition, and an invalid state the supported paths cannot reach.
State which combinations and transitions remain unassessed. A typed variant alone establishes neither business validity nor reachability.

For [DOMAIN-R06](../requirements/domain.md#domain-r06), connect an alleged bypass to a permitted mutation or supported update path that can break the accepted invariant.
For example, mutable fields alone do not establish a violation when supported operations preserve the rule and no permitted mutation bypasses them.
A supported import path that constructs a successful job without its required output does establish a violation of the accepted state rule.
If support for a suspected path is unknown, report that uncertainty. Do not label the path forbidden or supported from its technical possibility alone.

<a id="domain-m05"></a>
<a id="assess-external-input-validation"></a>
### DOMAIN-M05. Assess external input validation

For [DOMAIN-R05](../requirements/domain.md#domain-r05), and [DOMAIN-R07](../requirements/domain.md#domain-r07) where applicable, trace relevant external data to its first consequential use:

1. Identify input sources within scope, including requests, configuration, files, messages, and provider responses where relevant.
2. Establish constraints from their contracts and the operation's rules. Distinguish shape, range, units, cross-field relationships, existence, ownership, and current eligibility.
3. Locate validation at receipt and eligibility decisions before the effects they protect. Inspect alternate entry points, defaults, casts, and construction that bypasses validation.
4. Compare a representative invalid value with a valid boundary value. Check rejection for the intended reason and whether an invalid input leaves prohibited effects.

Separate checks at receipt from decisions that require current state at the write. A well-formed identifier can still name another account's record.
Assess each material input source. A validated HTTP model provides no evidence about a separate import command.
An undocumented range is an unresolved contract, not permission to invent a limit.
