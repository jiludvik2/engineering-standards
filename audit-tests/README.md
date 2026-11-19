# Find useful protection and waste in tests

Use `audit-tests` to assess a bounded change, feature, subsystem, or test suite. It supports
Python, React, and Next.js through the repository's existing tools.

The audit asks which plausible failure each test detects by tracing its input through production
code to the assertion. That distinguishes useful overlap from tests that add maintenance work
without distinct protection. Test count and coverage percentage are not substitutes for this
judgment. See the [engineering standards methodology](../audit-codebase/methodology.md) for the wider approach.

## Install or use from the checkout

From this repository's root, with Python 3.10 or later:

```sh
python3 scripts/install.py --target /absolute/path/to/project/.agents/skills
```

The installer copies all four skills and their library. It refuses existing destinations.
Keep or back up an existing installation before replacing it. Installed copies work without
this checkout. Restart your agent session to refresh discovery. Installation does not adopt standards.

Without installation, ask the agent to read `audit-tests/SKILL.md` from this checkout.
Use the skill invocation syntax supported by your agent. The examples below use `$skill-name`.

## Request a bounded audit

Name the change, behavior, or test directory and what you want to learn. Provide accepted
requirements or contracts where available. The agent inspects implementation, assertions,
fixtures, collection, and CI where they affect the question.

For coverage and assertion strength:

> Use $audit-tests to audit tests for job completion. Check successful completion, missing
> output, and concurrent cancellation against the accepted behavior. Return findings without
> changing files.

For maintenance cost:

> Use $audit-tests to find redundant or brittle tests in the billing service suite. Identify
> coherent removals or consolidations and explain which distinct failure detection must remain.
> Keep this assessment read-only.

Expect an overall assessment, relevant existing protection, prioritised recommendations, and
material retention decisions and limits. Findings distinguish confirmed problems from suspected
gaps and state what was inspected, executed, or left unverified.

Safe, relevant bounded local tests can run automatically. Before external-network or slow tests,
the skill follows an existing user or repository policy, or asks whether to run automatically
within disclosed bounds, ask per command, or skip and report the limit. It does not install tools
or create new infrastructure to complete an audit.

## Authorize cleanup when you want changes

An audit is read-only by default. To apply supported cleanup, request it explicitly:

> Use $audit-tests to prune the agreed redundant tests in the billing service suite. Preserve
> distinct failure detection, remove unused test support, and run the relevant affected checks.

This permits the affected test and test-support cleanup. Production behavior changes,
architecture decisions, and new infrastructure need authorization through the active workflow.
A green suite after deletion does not prove the deleted protection was redundant.

For the checking arrangement beyond detailed tests, use
[audit-verification](../audit-verification/README.md). See [the complete instructions](SKILL.md)
for audit boundaries and execution policy.
