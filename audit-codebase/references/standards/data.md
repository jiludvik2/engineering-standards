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

### Data evolution, recovery, and retries

<a id="data-r06"></a>
#### DATA-R06. Supported persistent-data evolution
Changes to stored representations (databases and files) preserve required data and meaning across supported upgrades, with a defined continuation or repair path on interruption. Where rollback is supported, data stays usable by supported versions. Does not mandate reversible migrations or zero-downtime upgrades.

<a id="data-r07"></a>
#### DATA-R07. Usable recovery of important data
Important persistent data has accepted recovery needs (loss/time targets where consequential) and a usable restore or reconstruction path for the intended application version. Derived data may be rebuilt from an authoritative source. Backup creation alone does not prove usable recovery.

<a id="data-r08"></a>
#### DATA-R08. Defined, durable, identity-scoped retry and duplicate handling
Where retries can duplicate effects or an external outcome can remain uncertain, define retry and recovery behaviour. When duplicate handling is implemented:
- Retain one stable operation identity scoped to the relevant account, resource, or operation (retries do not auto-generate a new identity).
- Store relevant request content and outcomes durably (atomically with local state changes where atomicity is required).
- Define request equivalence; return the recorded outcome or explicit in-progress status on equivalent replay, and reject conflicting reuse.

### Database selection *(new-repo opt-in)*

<a id="data-r12"></a>
#### DATA-R12. Structured-data persistence and querying
Database choice is per repository (SQLite and DuckDB are established options, not universal requirements). Document and test the selected engine, connection setup, and writer policy.

### Durable file integrity and path safety

<a id="data-r13"></a>
#### DATA-R13. Atomic durable file writes and portable roots
Keep raw or original source inputs immutable; write derived outputs or new revisions instead of mutating completed inputs or prior revisions in place. Publish durable file updates (manifests, snapshots, exports, downloaded originals) atomically via a temporary file in the same destination directory + flush/`fsync` + atomic replace (`os.replace`), cleaning up the temporary file on error and never unlinking an existing target before its replacement is staged. Store persisted cross-file references relative to a declared data or library root rather than hardcoded absolute host paths.

<a id="data-r14"></a>
#### DATA-R14. Contained filesystem paths and symlink safety
Canonicalize and validate externally derived paths, filenames, and identifiers before filesystem reads, writes, or recursive deletes, verifying containment inside the intended root and rejecting path traversal (`..`), unexpected absolute paths, unexpected symlinks, and empty or root delete targets.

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
| Atomic durable file writes (`DATA-R13`) | Same-directory temp file + `fsync` + `os.replace` + root-relative refs | Interrupt or fail mid-write; verify prior target stays intact, no temp leak, and persisted refs relocate cleanly across root moves. |
| Path & symlink containment (`DATA-R14`) | Canonical root containment check + basename/ID validation + symlink refusal | Pass traversal (`../`), absolute path, and symlink targets alongside a valid control ([VERIFY-A03](verification.md#verify-a03)). |

- **Watch these pitfalls:**
  - A DB rollback cannot undo an external message or payment; combine with [COMM-R01](communication.md#comm-r01) for uncertain external outcomes.
  - Check documented "single-writer" claims against actual launch paths (cron, workers, repair commands)—one worker per process does not exclude overlapping processes.
  - For **upgrades (`DATA-R06`)**: test in Pre-PR/PR CI of the PR changing storage formats using representative populated earlier-version data (an empty schema proves nothing), including interruption/continuation and rollback only where promised.
  - For **recovery (`DATA-R07`)**: a replica that replays destructive writes does not recover deleted data. Watch split-brain recovery where an older DB snapshot is restored while queues/providers retain later messages or completed external effects—reconcile before resuming pending work.
  - For **retries (`DATA-R08`)**: a provider's immediate "not found" may lag; a fresh identity or expired dedup record does not make replay safe.
