# Persistence and recovery actions and methods

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

For the caller-visible promise and atomic unit, see [operation ownership assessment](domain.md#domain-m02).

## Persistence and recovery actions

### Verify persistence guarantees

<a id="wp-004"></a>
<a id="verify-persistence-guarantees"></a>
<a id="data-a01"></a>
#### DATA-A01. Verify persistence with the actual engine

For persistence guarantees, exercise the relevant constraint, failure, or concurrent-write case against the selected engine. State what remains unverified.


## Methods

<a id="data-m01"></a>
<a id="persistence-concurrency-and-retries"></a>
### DATA-M01. Persistence, concurrency, and retries

Use this section to implement, change, or assess persistent guarantees, competing writers, retries, or uncertain external effects. Apply [DATA-A01](#data-a01) where its verification trigger applies.

Select mechanisms for the promised guarantee, including [atomicity](../requirements/data.md#data-r01), [durable invariants](../requirements/data.md#data-r02), and [competing-writer protection](../requirements/data.md#data-r05). The table gives options, not a required architecture:

| Guarantee | Production mechanism | Executable evidence |
|---|---|---|
| Stored facts satisfy expressible invariants | Database constraints and required connection settings. | Attempt a violating write against the selected engine. |
| Related database updates succeed or fail together | An explicit transaction covering the atomic unit. | Trigger a failure between updates and inspect durable state. |
| A competing writer cannot invalidate a decision | A conditional write, or suitable locking and isolation. | Exercise a stale revision or competing-writer case. |
| Retrying an operation does not duplicate its intended effect | An operation identity and durable duplicate handling where retries can duplicate effects. | Retry after success and after a relevant interruption. |

A transaction does not automatically provide all four guarantees. A database rollback cannot undo an external message or payment. Define recovery under [DATA-R08](../requirements/data.md#data-r08). Add an outbox or other coordination only when the guarantee warrants it. Other persistence systems may supply atomicity without a relational transaction.

Choose coordination according to the decision's scope:

- For eligibility conditions expressible in one write, use a conditional update and inspect whether it matched. A prior check followed by an unconditional write is insufficient.
- For several database writes that must succeed together, use a transaction covering that unit or an equivalent atomic mechanism. Include a conditional update where competing writers matter.
- For decisions involving several records, identify which concurrent changes could invalidate them. Choose constraints, a redesigned atomic operation, or suitable engine-supported locking or isolation. A transaction alone may be insufficient.

When duplicate handling is required, apply [DATA-R09 through DATA-R11](../requirements/data.md#data-r09) and [COMM-R01](../requirements/communication.md#comm-r01):

- Choose an operation identity stable across retries of the same intent. Scope it to the relevant account, resource, or operation. Do not generate a new identity for every attempt.
- Store the relevant request content and outcome durably. Claim the identity and record local state changes atomically where that guarantee is required.
- For a repeated identity with equivalent content, return the recorded outcome or explicit in-progress status. Reject reuse with different content. Define equivalence from the operation's meaning.
- If a provider may have accepted an external effect before a timeout, keep the outcome uncertain until resolved. Another attempt needs authoritative resolution that excludes duplicate effects or an established provider guarantee for replaying the same intent. Safe replay may recover the result without a separate status lookup. An internal identity alone cannot supply that guarantee.

Document the engine, connection setup, supported writers, and transaction policy under [DATA-R03](../requirements/data.md#data-r03). SQLite and DuckDB need their own engine-specific policies. A passing scenario establishes the exercised case, not every possible interleaving.

The optional [complete-a-job walkthrough](../examples/complete-a-job.md) connects these mechanisms for one assumed operation.

<a id="data-m02"></a>
<a id="assess-concurrent-writers"></a>
### DATA-M02. Assess concurrent writers

For [DATA-R04](../requirements/data.md#data-r04) and [DATA-R05](../requirements/data.md#data-r05), establish the supported execution model before judging a lock or transaction:

1. Identify relevant actors and how they start, overlap, stop, and recover. Inspect deployment settings, schedules, worker configuration, and supported repair commands.
2. Identify shared records or resources, the facts each actor reads, and the decisions and writes that depend on those facts.
3. Determine which competing changes can invalidate each decision before its effect. Include a previous owner that can resume after a lease expires where relevant.
4. Inspect the actual engine, connection settings, conditional writes, lock scope, and ownership checks against those overlaps.
5. Select a schedule that challenges the guarantee, such as two claims after the same read. Inspect resulting state and effects, with a nonconflicting control.

Check a documented single-writer assumption against supported launch paths. One worker per process does not exclude overlapping processes.
If the writer model is unknown, leave dependent protection unverified rather than assuming either serial execution or arbitrary deployments.
Report the schedules exercised and those still unresolved. A serial test cannot establish competing-writer protection.

Select evidence for the failure being prevented. These examples do not mandate a test distribution. Tool names are examples for existing repositories. Applicable new-repository requirements govern selected tools. Combine layers only when they detect distinct failures, and preserve required repository checks.

| Possible failure | Evidence to select |
|---|---|
| A constraint, rollback, or competing-write failure | An integration test against the selected database with the relevant connections and writer arrangement. |

<a id="data-m03"></a>
<a id="assess-retries-and-uncertain-effects"></a>
### DATA-M03. Assess retries and uncertain effects

For [DATA-R08 through DATA-R11](../requirements/data.md#data-r08) and [COMM-R01](../requirements/communication.md#comm-r01), establish what a repeated operation means:

1. Distinguish a retry of the same intent from a legitimate new operation. Identify the account, resource, identity lifetime, and content that determine equivalence.
2. Trace how callers retain the identity across retries and how the implementation handles concurrent duplicates, conflicting reuse, and expired records.
3. Examine interruption before an effect, after acceptance, and before its outcome is recorded or returned. Determine what the next attempt can know in each case.
4. For an uncertain external effect, identify authoritative resolution that makes another attempt safe, or a provider contract that guarantees safe replay. Check stable identity, equivalent content, provider scope, concurrent replay semantics, and the retention window. Keep attempts bounded.
5. Compare retry after success, equivalent content, conflicting content, and a permitted new operation. Inspect durable records and externally visible effects where execution is permitted.

Field equality alone does not define business equivalence. Derive any normalization or ignored fields from the accepted contract.
A provider's immediate "not found" response does not establish nonacceptance if its status lookup can lag.
A fresh identity or a replay after the guarantee expires does not by itself make another attempt safe.
If neither authoritative resolution nor safe replay is supported, inspect the defined recovery path rather than issuing another attempt.
If equivalence or the provider guarantee remains unsettled, report the specific missing rule and leave dependent retry safety unverified.

<a id="data-m04"></a>
<a id="persistent-data-evolution"></a>
### DATA-M04. Persistent-data evolution

For [DATA-R06](../requirements/data.md#data-r06), start with data that a supported earlier version actually stores.
A fresh schema or an empty directory does not establish an upgrade path.
Include stored file formats as well as database schemas, and preserve required meaning such as units, defaults, and identity.
The supported upgrade range determines the required conversions. Permanent support for every historical version is unnecessary.

A version marker, ordered migration, atomic file replacement, checkpoint, or restartable conversion may fit the change.
Choose the mechanism for the actual storage and interruption risks.
A transaction may protect one migration without making the complete upgrade atomic.
Define how a stopped upgrade continues or repairs its partial result without losing required data.
Forward repair can satisfy the requirement when rollback is unsupported.
Where rollback or mixed-version operation is supported, account for the representations those application versions can read and write.
Neither reversible migrations nor zero-downtime deployment is universal.

<a id="data-m05"></a>
<a id="assess-a-supported-data-upgrade"></a>
### DATA-M05. Assess a supported data upgrade

Use this assessment for the selected upgrade scope, not every historical format:

1. Establish supported starting data, target application versions, required meaning, and any supported rollback or mixed-version conditions from accepted contracts.
2. Trace conversions and application reads and writes through those versions. Identify destructive steps and interruption points.
3. Inspect continuation or repair after a relevant partial conversion. Check that rerunning the supported path preserves required data.
4. Select evidence using representative populated earlier data. Include a relevant interruption and supported recovery, plus rollback only where promised.
5. Inspect the resulting data through the intended application version. Report unsupported transitions and unverified cases.

Apply [VERIFY-A03](verification.md#verify-a03) and [VERIFY-A04](verification.md#verify-a04) when changing affected safeguards or entry points.
For database persistence guarantees, apply [DATA-A01](#data-a01) against the selected engine.
A read-only assessment can use source and retained evidence. Assessment alone does not require executing migrations or [VERIFY-A10](verification.md#verify-a10).

Select evidence for the failure being prevented. These examples do not mandate a test distribution. Tool names are examples for existing repositories. Applicable new-repository requirements govern selected tools. Combine layers only when they detect distinct failures, and preserve required repository checks.

| Possible failure | Evidence to select |
|---|---|
| A populated database or stored file loses data or meaning on upgrade | Upgrade representative supported earlier data and inspect it through the intended application version. Interrupt a consequential conversion and exercise continuation or repair. Check rollback only where supported. |

<a id="data-m06"></a>
<a id="important-data-recovery"></a>
### DATA-M06. Important-data recovery

For [DATA-R07](../requirements/data.md#data-r07), distinguish authoritative data from derived data that can be rebuilt.
Classify importance and acceptable loss or delay from accepted user and operational needs.
Do not invent recovery targets or require a formal recovery program for every stored value.
An index may be reconstructible while original user submissions need an independent recovery source.
Reconstruction is usable only if the required authoritative input remains available.

A backup, replica, export, or retained source may support recovery, depending on the failure it survives.
A replica that repeats a destructive write may not recover the deleted data.
The recovery path includes the format, configuration, dependencies, and application version needed to consume the recovered data.
Where loss or delay is consequential, choose evidence against the accepted loss and recovery-time needs.
No particular backup vendor, schedule, or storage platform is required.

Where recovery restores older state while queues, providers, or other stores retain later state,
identify which data is recovered together and which messages, external effects, or operation history
survive independently. A readable snapshot alone does not establish safe resumption of work.
For example, resuming a restored pending payment after losing its later completion record can repeat
an effect that the provider did not roll back. Apply the relevant [retry and uncertain-effect rules](../requirements/data.md#retries-and-duplicate-handling)
, [uncertain external outcomes](../requirements/communication.md#comm-r01), and the [communication contract](../requirements/communication.md#comm-r02) to resumed processing.
Consistent recovery points, retained operation history, authoritative reconstruction, or provider
reconciliation may support safe resumption. Keep uncertain work pending where safe resumption
cannot yet be established. Select mechanisms for the accepted recovery and duplicate-handling
guarantees rather than requiring one backup architecture or a distributed transaction.

<a id="data-m07"></a>
<a id="assess-recovery-of-important-data"></a>
### DATA-M07. Assess recovery of important data

1. Identify the important data, accepted recovery needs, and relevant loss or corruption scenarios. Distinguish reconstructible data and its authoritative inputs.
2. Trace what survives each scenario and how restoration or reconstruction obtains it. Inspect retention and dependencies that affect usability, including independently retained messages, external effects, and duplicate-handling history where relevant.
3. Inspect the recovery instructions and intended application version, including configuration and conversion needs. Establish what must be reconciled before affected work resumes.
4. Select permitted evidence of recovery into isolated storage. Where relevant, combine an earlier recovery point with surviving later messages or effects. Inspect required records, meaning, and resumed processing through the supported interface, not only the backup command's success.
5. Compare the result with accepted loss, time, and duplicate-handling guarantees. Identify lost or uncertain work explicitly. Accepted loss targets do not imply zero loss. Report untested scenarios and unavailable evidence without claiming the recovery path failed.

When implementing recovery safeguards, use applicable [VERIFY-A03](verification.md#verify-a03), [VERIFY-A04](verification.md#verify-a04), and [DATA-A01](#data-a01).
Use [VERIFY-A10](verification.md#verify-a10) when consumer-facing execution is required by the task.
Read-only assessment alone authorizes neither a restore nor a production recovery exercise.

Select evidence for the failure being prevented. These examples do not mandate a test distribution. Tool names are examples for existing repositories. Applicable new-repository requirements govern selected tools. Combine layers only when they detect distinct failures, and preserve required repository checks.

| Possible failure | Evidence to select |
|---|---|
| A backup cannot supply usable application data | Restore or reconstruct into isolated storage, then inspect required records and meaning through the intended application version. Compare loss and recovery time with accepted needs where consequential. |
