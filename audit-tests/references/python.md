# Python test audit guidance

Load this reference only when the audited scope contains Python behavior or Python test tooling. Follow
repository conventions and detected framework versions rather than imposing these examples.

## Discovery and execution

- Inspect pytest or unittest configuration, test paths, markers, ignore rules, plugins, and CI commands.
- Distinguish collected tests from files whose names merely resemble tests. Check skipped, xfailed,
  deselected, quarantined, and retry-managed cases when they affect the claimed evidence.
- Inspect markers and fixtures that distinguish offline tests from tests requiring remote APIs, cloud
  emulators, downloaded models or data, credentials, or paid services. A test is not hermetic merely
  because pytest starts it on the local machine.
- Use configured duration reports, retained CI timings, or observed focused runs to support a `slow`
  classification. Do not assume every database or integration test is slow.
- Treat an existing coverage report as revision- and configuration-specific. Inspect relevant uncovered
  branches instead of using a percentage as a quality verdict.

## Fixtures and isolation

- Check fixture scope against the state it creates. Session- or module-scoped mutable fixtures can make
  tests order-dependent even when each test passes alone.
- Check cleanup for databases, files, environment variables, clocks, caches, queues, ports, and global
  registries when the audited behavior uses them.
- For database behavior, establish whether rollback fixtures, committed transactions, constraints,
  concurrency, and the selected database engine preserve the production property being claimed.

## Patching and doubles

- Confirm that `patch` or monkeypatch targets the name looked up by the subject, not merely the module
  where a dependency was originally defined.
- Check whether mocks preserve the relevant return, exception, protocol, ordering, and side-effect
  semantics. Exact call assertions are useful only when the interaction itself is the contract.
- Prefer real collaboration at the boundary whose compatibility is under test. Do not condemn a double
  that isolates an irrelevant, slow, nondeterministic, or externally controlled dependency.

## Async and process behavior

- Confirm async tests are actually executed by the configured plugin and event-loop policy.
- Check awaited completion, cancellation, timeout, background-task, and concurrency behavior only when
  relevant to the claimed contract.
- A synchronous fake may not establish behavior that depends on scheduling, streaming, process
  isolation, or a real transport. Report the precise gap rather than demanding broad end-to-end tests.
