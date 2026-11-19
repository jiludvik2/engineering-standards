# Complete a job

Use this optional design walkthrough with the [persistence guidance](../actions-and-methods/data.md#data-m01) and [domain models and operations guidance](../actions-and-methods/domain.md). Return to the [task router](../select-relevant-standards.md#find-guidance-for-the-task) for the authorised repository work.

## Work through one operation

*Optional example.* All rules and steps in this example belong to its assumed scenario, not to every project.

Use this illustrative `complete_job()` design to connect domain validation, state transitions, persistence, and duplicate handling. Its assumed requirements are not defaults for other projects:

- Only a running job may newly complete.
- Completion records an existing artifact and advances the job's revision.
- A repeated successful request with the same operation identity and content returns the recorded outcome.
- Reusing that identity with different content is an error. A distinct request against a completed job is an invalid transition.
- This operation has no external side effect.

Implement the design as follows:

1. Validate the incoming job ID, artifact ID, expected revision, and operation identity. Pass named values to `complete_job()`. Use distinct checked ID types if interchange is a demonstrated risk.
2. Represent `Running` and `Succeeded` explicitly. Require an artifact ID in `Succeeded`. Keep the transition logic in the operation, shared by the route and worker.
3. Begin a transaction. Resolve duplicate operation identities through an engine-supported atomic claim, protected by uniqueness. For a recorded success, compare the stored request content before returning its outcome. Handle a competing uncommitted claim through the engine's defined conflict or wait behaviour. Do not execute both attempts independently.
4. For a new request, conditionally update the matching job only if its state is running and its revision equals the expected revision. Advance the revision and record the artifact in that write. If no row matches, roll back the claim and return the defined conflict or transition error.
5. Store the request content and successful outcome in the same transaction. Commit both the job update and the outcome record, or roll both back. Enforce the artifact relationship through a suitable constraint and required connection settings.
6. Use API tests for malformed input and response mapping. Use the real store to test rollback, stale revisions, and competing claims. Confirm that a retry after a committed success returns the recorded outcome without another update. Use a different operation identity when testing stale-write rejection so duplicate handling cannot hide that path.
7. Keep focused checks for the distinct protections. Add a browser journey only if the changed user workflow needs browser-to-backend evidence. Have the required CI gate enforce the relevant required checks.

For the worked scenario, inspect the durable job revision and operation record after each relevant failure or retry. Verify same-identity, different-content rejection and distinct-request invalid-transition behaviour. A crash before commit must leave no partial success. A lost response after commit must permit recovery of the recorded outcome.

Do not copy this transaction design into a provider operation without revisiting external effects and uncertain outcomes. Confirm its concurrency behaviour against the repository's actual database.

## Consolidate the owning operation

*Optional example.* Suppose routes and workers currently assemble `check_job()` followed by
`save_completion()`. Moving the sequence into `complete_job()` reduces what each caller must
know when that operation owns the validation and coordinated update. Removing an empty wrapper
can be useful; removing this owning operation would distribute its work back to the callers.
An unrelated payroll operation stays separate even if it uses the same database.

Replace obsolete mock call-order assertions with successful completion and invalid-transition
tests through `complete_job()`, unless call order is itself an independent contract. Preserve
the competing-claims test: a serial happy path cannot detect duplicate completion under concurrency.
Read the [design method](../actions-and-methods/design.md#design-m05) and
[test replacement method](../actions-and-methods/verification.md#replace-tests-after-consolidation)
for the general advice and its limits.
