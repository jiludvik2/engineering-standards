# Component communication actions and methods

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

These methods explain [COMM-R02](../requirements/communication.md#comm-r02) and [COMM-R03](../requirements/communication.md#comm-r03). Their mechanisms and examples add no independent requirements, infrastructure, or checking policy.

## Methods

<a id="comm-m01"></a>
<a id="applicability-and-boundaries"></a>
### COMM-M01. Applicability and boundaries

Communication matters when components depend on another participant's accepted input, outcome, or failure semantics.
An HTTP request, library call, worker handoff, callback, or event can carry such a contract.
The contract's detail follows the consequence of disagreement and the supported execution model.

Process, trust, deployment, and delivery boundaries answer different questions:

| Boundary | Consequence for the contract |
|---|---|
| Process | A peer can stop independently, and transport failure can hide the outcome. |
| Trust | Input and identity need the validation and permission checks appropriate to their source. |
| Deployment | Participants can run different versions where the supported rollout permits it. |
| Delivery | Handoff, retention, processing, and completion can occur at different times. |

These boundaries can overlap without coinciding.
An internal asynchronous task can share a process and disappear on restart.
A durable queue can retain work across deployments and redeliver it after a worker fails.
Neither the word "async" nor a queue-shaped interface establishes durability, ordering, or successful processing.
An ordinary internal call does not need a messaging protocol solely because it crosses a module.

Existing [operation ownership](domain.md#domain-m01),
[domain values and validation](domain.md#domain-m03), and
[persistence guidance](data.md#data-m01) retain their own scope.
Communication guidance does not transfer business rules to a transport adapter or require duplicate validation between trusted internal operations.

<a id="comm-m02"></a>
<a id="contract-meaning-and-responsibility"></a>
### COMM-M02. Contract meaning and responsibility

An accepted contract explains what each participant can rely on, independently of what the current implementation happens to do.
Relevant details include input meaning and representation, required and optional fields, units, defaults, identity, and permission context.
Success and error responses carry business meaning as well as a status or schema.
For example, "accepted" may promise durable responsibility for later work while "completed" promises that the business effect occurred.

Responsibility is concrete when the contract identifies which component validates receipt, owns the business decision, records the outcome, and communicates failure or completion.
For asynchronous work, responsibility also covers retry scheduling and terminal failure recovery where those paths exist.
This can appear in existing API guidance, types, schemas, operation documentation, or maintained examples.
A separate contract registry is not required.

Representation agreement alone leaves room for semantic disagreement.
Two consumers can decode the same integer but disagree on its currency unit.
An error that means "rejected without effect" differs from one that means "the effect may have occurred".
Validation at receipt follows [DOMAIN-R05](../requirements/domain.md#domain-r05), while current business eligibility remains with the owning operation.

<a id="comm-m03"></a>
<a id="synchronous-calls-and-uncertain-outcomes"></a>
### COMM-M03. Synchronous calls and uncertain outcomes

A synchronous contract can distinguish rejection before execution, successful completion, known failure, and an uncertain outcome.
Where timing affects correctness, the supported deadline includes the relevant connection, queue, execution, and retry time.
A caller's timeout can occur after the peer committed an effect but before the caller received the response.
Stopping the wait does not prove remote cancellation or rollback.

Cancellation semantics depend on what the recipient can still stop and how the caller learns the result.
If partial effects are possible, the contract identifies their visibility and the supported recovery or compensation.
A compensation is another operation with its own possible failure, rather than evidence that the first effect never happened.

Retry policy follows [DATA-R08 through DATA-R11](../requirements/data.md#retries-and-duplicate-handling) and [COMM-R01](../requirements/communication.md#comm-r01).
Relevant questions include which failures are retryable, which participant retries, and what bounds total attempts and elapsed time.
Retries at several layers can multiply attempts against an unavailable peer.
Under COMM-R01, an uncertain external effect permits another attempt only after authoritative resolution excludes duplication or an established provider contract guarantees safe replay of the same intent.
Safe replay may recover the outcome without a separate lookup.
Check identity, content equivalence, provider scope, concurrent replay semantics, retention, and bounded attempts through the [retry assessment](data.md#data-m03).
If neither path is supported, follow the defined recovery behaviour and retain the uncertain outcome until resolved.
A local retry identity cannot create guarantees absent from the provider's contract.

<a id="comm-m04"></a>
<a id="asynchronous-delivery-and-completion"></a>
### COMM-M04. Asynchronous delivery and completion

An asynchronous contract distinguishes the stages that actually exist in its supported mechanism.
The following stages are a vocabulary for examining that mechanism, not a prescribed sequence or required broker:

| Stage | Meaning to establish |
|---|---|
| Producer commit | The producer's local state becomes durable, if local persistence is involved. |
| Publication | The producer attempts or completes the handoff to the delivery mechanism. |
| Acceptance | The recipient or delivery mechanism accepts responsibility under its stated durability and retention terms. |
| Processing | A consumer begins handling the work. |
| Effect | The intended local or external change occurs. |
| Consumer commit | The consumer records its state or result durably, if persistence is involved. |
| Acknowledgement | The delivery mechanism receives the signal that changes its retry or retention behaviour. |
| Business completion | The accepted business promise is fulfilled and its outcome can become known to the interested participant. |

Some stages coincide, occur in a different order, or do not exist for a particular mechanism.
A publication confirmation, consumer acknowledgement, or handler return establishes only what that contract promises.
None inherently establishes business completion.

Consequential interruption points include a producer commit before publication, publication before confirmation,
an effect before its durable result, and a consumer commit before acknowledgement.
The recovery path depends on what survives and what the next participant can know at each point.
For example, a crash after an effect but before acknowledgement can cause redelivery of work whose effect already occurred.

Promised atomicity and duplicate handling use the existing
[persistence and retry mechanisms](data.md#data-m01).
An outbox, inbox, or transactional handoff can address a demonstrated gap, but none is universal.
An "exactly once" label needs a defined scope and evidence for the relevant effects.
A broker's delivery promise alone does not establish exactly one external business effect.

<a id="comm-m05"></a>
<a id="retries-terminal-failures-and-replay"></a>
### COMM-M05. Retries, terminal failures, and replay

Where repeated delivery is possible, the contract explains whether and how the same intent can be processed again.
Stable operation identity, content equivalence, durable outcomes, and uncertain external effects follow
[DATA-R09 through DATA-R11](../requirements/data.md#data-r09) and [COMM-R01](../requirements/communication.md#comm-r01) under their existing conditions.
A newly generated delivery-attempt identifier does not necessarily identify a new business intent.

For retrying consumers, relevant policy includes retryable failures, attempt or elapsed-time limits, and delays.
Terminal handling covers exhausted retries and poison messages that fail repeatedly for their content.
The supported outcome can be rejection, quarantine, or another explicit recovery path.
Quarantine alone does not tell an interested caller whether the business operation completed.

Where replay or redrive is supported, its meaning includes who may initiate it, what data and versions it uses,
and whether it repeats the original intent or creates a new one.
Duplicate records and retained messages can expire at different times.
Replay safety depends on those lifetimes and on whether earlier effects remain identifiable.

<a id="comm-m06"></a>
<a id="ordering-staleness-and-capacity"></a>
### COMM-M06. Ordering, staleness, and capacity

Where order affects the business result, the contract identifies its scope, such as a single account or resource.
Concurrent consumers, retries, and redelivery can change processing order even when publication order is stable.
Version checks, sequence rules, or commutative operations are possible protections for the accepted ordering guarantee.
Stale or expired work has defined meaning where acting on it could violate the operation's rules.
Its timestamp alone does not establish permission to discard it.

Where load or outages threaten the promised behaviour, relevant capacity policy includes bounded concurrency,
queue limits, backpressure, and the outcome of refusing or delaying work.
Startup, dependency outages, and shutdown can affect responsibility for accepted work.
If draining or recovery is supported, the contract explains what happens to in-flight work when that process stops.
These concerns do not require a queue, worker fleet, or deployment system where none is needed.

<a id="comm-m07"></a>
<a id="evolution-across-supported-versions"></a>
### COMM-M07. Evolution across supported versions

Compatibility covers both representation and business meaning under COMM-R03.
A schema-compatible field addition can still change a default, unit, error meaning, or completion promise.
Relevant combinations follow the supported producer and consumer versions, rather than every historical release.

Where mixed deployment is supported, rollout order can expose new producers to old consumers or the reverse.
Where rollback is supported, older code may encounter records or messages emitted by the newer version.
Retained messages can outlive the deployment that created them.
Those conditions determine whether a reader needs an old representation, a conversion, or an explicit rejection path.

Version markers, additive changes, dual readers, and bounded transition periods are possible mechanisms.
The supported compatibility window and retirement conditions determine which mechanism is useful.
A coordinated stop-and-upgrade deployment can have a different contract from a rolling deployment.
Permanent backward compatibility and mixed-version operation are not universal requirements.

<a id="comm-m08"></a>
<a id="observation-and-external-limits"></a>
### COMM-M08. Observation and external limits

Under [OPS-R01](../requirements/operations.md#ops-r01), useful diagnostics connect a failed or stalled interaction to its operation and next action without exposing secrets.
Correlation identity links observations across participants.
Duplicate-handling identity determines whether an attempt repeats the same business intent.
The two identities may relate, but a trace identifier alone does not establish duplicate protection.

Where completion is delayed, relevant observation distinguishes pending, stalled, retrying, failed, and completed work according to the contract.
Existing status responses, durable records, logs, or metrics may provide that evidence.
The mechanism follows the supported caller and recovery needs, rather than a universal dashboard or alerting requirement.

For an external provider outside the team's control, the supported contract includes its documented guarantees and known limits.
Adapter code and mocks cannot establish an unobserved provider outcome or prevent an uncontrolled provider change.
Reports distinguish local protection, permitted provider evidence, and behaviour that remains unknown.

<a id="comm-m09"></a>
<a id="assess-a-bounded-communication-contract"></a>
### COMM-M09. Assess a bounded communication contract

Use this method for the communication contract selected within the requested assessment boundary.
An assessment alone does not trigger consumer execution under VERIFY-A10.

1. Establish the accepted interaction and outcome from requirements, contracts, or decisions independent of the implementation under assessment.
2. Identify participants, responsibility transfers, supported versions, and relevant process, trust, deployment, and delivery boundaries.
3. Trace input, representation, success, failure, timing, and recovery through the actual producer, transport or handoff, and consumer paths in scope.
4. Select a consequential disagreement or interruption and a valid control. Include duplicates, ordering, retained messages, or partial effects only where relevant to the promise.
5. Compare source, configuration, retained results, or permitted focused execution with that promise. Inspect consequential state and effects where the claim requires them.
6. Report the supported conclusion, missing decisions, untested paths, and external limits in the existing assessment or task record.

Evidence follows [VERIFY-R04](../requirements/verification.md#verify-r04) and the
[communication failure examples](#communication-failure-examples).
Schema and contract tests can establish the representations and meanings they exercise.
They do not establish actual transport acknowledgement, redelivery, or interruption recovery.
Transport evidence is relevant when the claim depends on those behaviours.
Persistence claims retain [DATA-A01](data.md#data-a01) where it applies.
Unknown supported versions or unsettled completion semantics limit the dependent conclusion without proving an implementation defect.

Select evidence for the failure being prevented. These examples do not mandate a test distribution. Tool names are examples for existing repositories. Applicable new-repository requirements govern selected tools. Combine layers only when they detect distinct failures, and preserve required repository checks.

<a id="communication-failure-examples"></a>

| Possible failure | Evidence to select |
|---|---|
| Wrong HTTP validation, status, or wire representation | An API test through the actual application routing and serialization, using HTTPX or existing tooling. |
| A provider behaves differently from an adapter's assumptions | A permitted contract or integration check. A mock only exercises the assumed response. |
| A synchronous timeout follows a committed effect | Interrupt the response after the effect commits, then inspect the caller's uncertain outcome and the supported reconciliation or retry path. |
| Producer and consumer disagree on representation or meaning | Check accepted examples through the actual encoder, decoder, and consumer interpretation for supported combinations. Schema compatibility alone does not establish semantic compatibility. |
| A worker crashes after an effect but before acknowledgement | Exercise that interruption and redelivery through the relevant transport when claiming its delivery behaviour. Inspect durable effects and duplicate handling. |
| Retained messages outlive a deployment version | Process representative old messages with supported consumers, including rollout or rollback combinations where supported. Inspect the promised business outcome. |
| Broken browser-to-backend wiring | A selected Playwright journey against the real local backend, with relevant resulting state inspected. |
