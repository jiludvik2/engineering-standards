# Find useful protection and waste in tests

Use `audit-tests` to assess a bounded change, feature, subsystem, or test suite across any
language or framework through the repository's existing tools (with bundled deep-dive guides for
Python, React, and Next.js).

The audit asks which plausible failure each test detects by tracing its input through production
code to the assertion. That distinguishes useful overlap from tests that add maintenance work
without distinct protection. Test count and coverage percentage are not substitutes for this
judgment. See [audit-codebase](../audit-codebase/README.md) for broader codebase and standards
assessments.

## Install or use from the checkout

From the collection root (Python 3.10+):

```sh
python3 scripts/install.py --target /absolute/path/to/project/.agents/skills
```

Or ask your agent to read `audit-tests/SKILL.md` directly from this checkout. Installation does
not adopt standards or install test tooling.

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

Expect an impact-first report: an opening verdict, plain-English test gaps (ranking confirmed
problems and suspected gaps by concrete risk), full trade-off blocks for any scope decisions,
intentional retentions and limits, plus an optional `audit-report.md` evidence artifact on multi-file
suite audits.

## Authorize cleanup when you want changes

An audit is read-only by default. To apply supported cleanup, request it explicitly:

> Use $audit-tests to prune the agreed redundant tests in the billing service suite. Preserve
> distinct failure detection, remove unused test support, and run the relevant affected checks.

For broader verification credibility, CI selection, merge enforcement, or codebase standards, use
[audit-codebase](../audit-codebase/README.md). See [SKILL.md](SKILL.md) for full audit boundaries
and execution policy.
