# Persistence and recovery requirements

Select applicable groups through the [standards selector](../select-relevant-standards.md). Apply its [applicability and reference types](../select-relevant-standards.md#applicability). Section conditions remain part of each requirement when cited alone.

## Persistent updates

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-006"></a>
<a id="persistent-updates"></a>
<a id="data-r01"></a>
### DATA-R01. Promised atomicity

Where an operation promises all-or-nothing persistent changes, its persistence mechanism makes those changes succeed or fail together.

Enforcement and verification: [Persistence mechanisms and evidence, DATA-M01](../actions-and-methods/data.md#data-m01).

Required actions, when triggered: [Verify with the actual engine, DATA-A01](../actions-and-methods/data.md#data-a01).

<a id="cs-009"></a>
<a id="data-r02"></a>
### DATA-R02. Durable invariants

Where a stored-data invariant protects an operation's rules and the selected database engine can express it, a database constraint enforces it.

Enforcement and verification: [Persistence mechanisms and evidence, DATA-M01](../actions-and-methods/data.md#data-m01).

Required actions, when triggered: [Verify with the actual engine, DATA-A01](../actions-and-methods/data.md#data-a01).

<a id="cs-010"></a>
<a id="data-r03"></a>
### DATA-R03. Documented persistence policy

Where persistence policy protects an operation's rules, repository guidance identifies the actual database engine and required connection settings. It also records concurrency assumptions, transaction policy, and which processes or workers may write.

Enforcement and verification: [Persistence mechanisms and evidence, DATA-M01](../actions-and-methods/data.md#data-m01).

Required actions, when triggered: [Verify with the actual engine, DATA-A01](../actions-and-methods/data.md#data-a01).

<a id="cs-018"></a>
<a id="data-r04"></a>
### DATA-R04. Write-time eligibility

State-dependent eligibility is checked as part of the write. A prior read alone does not establish current eligibility.

Enforcement and verification: [Persistence mechanisms, DATA-M01](../actions-and-methods/data.md#data-m01), [Concurrent-writer assessment, DATA-M02](../actions-and-methods/data.md#data-m02).

Required actions, when triggered: [Verify with the actual engine, DATA-A01](../actions-and-methods/data.md#data-a01).

<a id="cs-020"></a>
<a id="data-r05"></a>
### DATA-R05. Protection against competing writers

When concurrent changes can invalidate an operation's decision, the operation and persistence mechanism protect that decision under the supported writer model.

Enforcement and verification: [Persistence mechanisms, DATA-M01](../actions-and-methods/data.md#data-m01), [Concurrent-writer assessment, DATA-M02](../actions-and-methods/data.md#data-m02).

Required actions, when triggered: [Verify with the actual engine, DATA-A01](../actions-and-methods/data.md#data-a01).


## Data evolution and recovery

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-070"></a>
<a id="data-evolution-and-recovery"></a>
<a id="data-r06"></a>
### DATA-R06. Supported persistent-data evolution

Changes to stored representations preserve required data and its meaning through supported upgrades. This includes databases and stored files. Interruption has a defined continuation or repair path. Where rollback is supported, the data remains usable by the supported application versions.

This requirement mandates neither reversible migrations nor zero-downtime upgrades.

Enforcement and verification: [Data-evolution mechanisms, DATA-M04](../actions-and-methods/data.md#data-m04), [Upgrade assessment, DATA-M05](../actions-and-methods/data.md#data-m05).

Required actions, when triggered: [Verify database guarantees, DATA-A01](../actions-and-methods/data.md#data-a01).

<a id="cs-071"></a>
<a id="data-r07"></a>
### DATA-R07. Usable recovery of important data

Important persistent data has accepted recovery needs and a usable restore or reconstruction path.

Where data loss or recovery delay has consequential effects, those needs define acceptable loss and recovery time. Recovery produces data usable by the intended application version. Derived data may be rebuilt from an authoritative source. Successful backup creation alone does not establish usable recovery.

Enforcement and verification: [Recovery mechanisms, DATA-M06](../actions-and-methods/data.md#data-m06), [Recovery assessment, DATA-M07](../actions-and-methods/data.md#data-m07).

Required actions, when triggered: [Verify database guarantees, DATA-A01](../actions-and-methods/data.md#data-a01).


## Retries and duplicate handling

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-021"></a>
<a id="retries-and-duplicate-handling"></a>
<a id="data-r08"></a>
### DATA-R08. Defined retry and recovery behaviour

Where retries can duplicate effects or an external outcome can remain uncertain, the operation has defined retry and recovery behaviour.

Enforcement and verification: [Retry mechanisms, DATA-M01](../actions-and-methods/data.md#data-m01), [Retry and uncertain-effect assessment, DATA-M03](../actions-and-methods/data.md#data-m03).

<a id="cs-022"></a>
<a id="data-r09"></a>
### DATA-R09. Stable duplicate-handling identity

When duplicate handling is implemented, retries of the same intent retain one operation identity. That identity is scoped to the relevant account, resource, or operation. A new attempt does not automatically receive a new identity.

Enforcement and verification: [Retry mechanisms, DATA-M01](../actions-and-methods/data.md#data-m01), [Retry and uncertain-effect assessment, DATA-M03](../actions-and-methods/data.md#data-m03).

<a id="cs-023"></a>
<a id="data-r10"></a>
### DATA-R10. Durable duplicate-handling records

When duplicate handling is implemented, relevant request content and outcomes are stored durably. Where atomicity is required, the identity claim and local state changes are recorded together or not at all.

Enforcement and verification: [Retry mechanisms, DATA-M01](../actions-and-methods/data.md#data-m01), [Retry and uncertain-effect assessment, DATA-M03](../actions-and-methods/data.md#data-m03).

<a id="cs-024"></a>
<a id="data-r11"></a>
### DATA-R11. Replay and conflicting reuse

When duplicate handling is implemented, the operation defines when request content is equivalent. A repeated identity with equivalent content returns the recorded outcome or an explicit in-progress status. Reuse with different content is rejected.

Enforcement and verification: [Retry mechanisms, DATA-M01](../actions-and-methods/data.md#data-m01), [Retry and uncertain-effect assessment, DATA-M03](../actions-and-methods/data.md#data-m03).


<a id="select-tools-for-a-new-repository"></a>
## Database selection

Apply these choices to code, dependencies, and tooling introduced into new repositories, only where their language and purpose apply. They do not select the agent's own research or browsing tools. Runtime instructions and source permissions govern those activities.

<a id="dd-040"></a>
<a id="data-r12"></a>
### DATA-R12. Structured-data persistence and querying

Database choice is per repository. Documentation and tests cover the selected engine, connection setup, and writer policy.

Enforcement and verification: [Engine and writer-policy evidence, DATA-M01](../actions-and-methods/data.md#data-m01).

Required actions, when triggered: [Verify with the actual engine, DATA-A01](../actions-and-methods/data.md#data-a01).

Procedure: [Verify persistence with the actual engine, DATA-A01](../actions-and-methods/data.md#data-a01),
for execution of persistence verification under its applicable conditions.

SQLite and DuckDB are established options, not universal database requirements.
