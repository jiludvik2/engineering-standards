# Persistence and recovery

Apply within adopted or instructed scope; see [governance](../governance.md).

## Requirements

### Persistent updates

<a id="data-r01"></a>
#### DATA-R01. Promised atomicity
Where an operation promises all-or-nothing persistent changes, its persistence mechanism makes those changes succeed or fail together.

<a id="data-r02"></a>
#### DATA-R02. Durable invariants
Where a stored-data invariant protects an operation's rules and the selected database engine can express it, a database constraint enforces it.

<a id="data-r03"></a>
#### DATA-R03. Documented persistence policy
Where persistence policy protects an operation's rules, repository guidance identifies the database engine, required connection settings, concurrency assumptions, transaction policy, and permitted writers.

<a id="data-r04"></a>
#### DATA-R04. Write-time eligibility
State-dependent eligibility is checked as part of the write; a prior read alone does not establish current eligibility.

<a id="data-r05"></a>
#### DATA-R05. Protection against competing writers
When concurrent changes can invalidate a decision, the operation and persistence mechanism protect that decision under the supported writer model.

### Data evolution and recovery

<a id="data-r06"></a>
#### DATA-R06. Supported persistent-data evolution
Changes to stored representations (databases and files) preserve required data and meaning across supported upgrades, with a defined continuation or repair path on interruption. Where rollback is supported, data stays usable by supported versions. Does not mandate reversible migrations or zero-downtime upgrades.

<a id="data-r07"></a>
#### DATA-R07. Usable recovery of important data
Important persistent data has accepted recovery needs (loss/time targets where consequential) and a usable restore or reconstruction path for the intended application version. Derived data may be rebuilt from an authoritative source. Backup creation alone does not prove usable recovery.

### Retries and duplicate handling

<a id="data-r08"></a>
#### DATA-R08. Defined retry and recovery behaviour
Where retries can duplicate effects or an external outcome can remain uncertain, the operation defines retry and recovery behaviour.

<a id="data-r09"></a>
#### DATA-R09. Stable duplicate-handling identity
When duplicate handling is implemented, retries of the same intent retain one operation identity scoped to the relevant account, resource, or operation—new attempts do not auto-generate a new identity.

<a id="data-r10"></a>
#### DATA-R10. Durable duplicate-handling records
When duplicate handling is implemented, relevant request content and outcomes are stored durably; where atomicity is required, the identity claim and local state changes commit together or not at all.

<a id="data-r11"></a>
#### DATA-R11. Replay and conflicting reuse
When duplicate handling is implemented, define when request content is equivalent. Repeated identity with equivalent content returns the recorded outcome or explicit in-progress status; reuse with different content is rejected.

### Database selection *(new-repo opt-in)*

<a id="data-r12"></a>
#### DATA-R12. Structured-data persistence and querying
Database choice is per repository (SQLite and DuckDB are established options, not universal requirements). Document and test the selected engine, connection setup, and writer policy.

## Triggered actions

<a id="data-a01"></a>
### DATA-A01. Verify persistence with the actual engine
For persistence guarantees, exercise the relevant constraint, failure, or concurrent-write case against the selected engine and state what remains unverified.

## Key mechanisms and assessment checks

| Guarantee | Production mechanism | Executable evidence |
|---|---|---|
| Expressible stored invariants | DB constraints + required connection settings (e.g., SQLite `PRAGMA foreign_keys`) | Attempt a violating write against the selected engine. |
| Atomic multi-update unit | Explicit transaction (or engine atomic unit) | Trigger failure between updates and inspect durable state. |
| Competing-writer safety | Conditional write (check matched row count), locking, or isolation | Exercise two competing claims after the same read; serial tests do not prove concurrency safety. |
| Duplicate-safe retries | Stable operation identity + durable outcome record | Retry after success, after interruption, and with conflicting content. |

- **Watch these pitfalls:**
  - A DB rollback cannot undo an external message or payment; combine with [COMM-R01](communication.md#comm-r01) for uncertain external outcomes.
  - Check documented "single-writer" claims against actual launch paths (cron, workers, repair commands)—one worker per process does not exclude overlapping processes.
  - For **upgrades (`DATA-R06`)**: test with representative populated earlier-version data (an empty schema proves nothing), including interruption/continuation and rollback only where promised.
  - For **recovery (`DATA-R07`)**: a replica that replays destructive writes does not recover deleted data. Watch split-brain recovery where an older DB snapshot is restored while queues/providers retain later messages or completed external effects—reconcile before resuming pending work.
  - For **retries (`DATA-R08..R11`)**: a provider's immediate "not found" may lag; a fresh identity or expired dedup record does not make replay safe.
