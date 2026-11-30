---
name: audit-verification
description: >-
  Assess whether a repository or subsystem's verification provides credible protection for important
  outcomes. Examine coverage, evidence, repeatability, check execution, CI and merge enforcement,
  and maintenance burden. Use for verification assessments and recommendations to improve checking
  arrangements. Read-only; not implementation, routine test execution, a detailed test-suite audit,
  or standards adoption.
---

# Audit verification

Focused verification-system assessment lens. Explain what existing verification establishes, which
consequential claims remain unsupported, and which checking improvements add the most protection.
Own standalone requests directly; when supporting a broader `audit-codebase` assessment, own the
verification judgments and return evidence, uncertainty, and recommendations for reconciliation.

## Scope, authority, and read-only boundary

Bound the repository, subsystem, or verification concern from the request; derive important
outcomes from governing instructions, requirements, contracts, and supported use (not from existing
tests alone). When bundled shared standards apply, read
[select-relevant-standards.md](../audit-codebase/references/select-relevant-standards.md),
[verification requirements](../audit-codebase/references/requirements/verification.md), and
[verification actions and methods](../audit-codebase/references/actions-and-methods/verification.md)
at the adopted revision (reading never adopts standards).

Stay **read-only**: do not edit code, tests, policy, CI, branch protection, or installs; do not
incur external cost or create new drivers. Before running any target command, inspect imports,
subprocesses, discovery, and symlinks for prohibited archived implementations—report blocked
required gates unverified and continue permitted checks without rewriting required commands.

## Trace protection across six concerns

Map important outcomes (including unguarded failure paths) through implementation, tests, runners,
config, CI, and retained results:

| Concern | What to establish |
|---|---|
| **Protection** | Which important behaviors, failures, boundaries, and cross-component contracts have credible evidence vs. remain unsupported? |
| **Credibility** | Does each method prove its claim with independent expected results and meaningful assertions? What do mocks, static checks, or metadata leave unproved? |
| **Execution** | Are intended checks actually collected and selected, or do wrappers, retries, exclusions, skips, or swallowed failures conceal gaps? |
| **Repeatability** | Can another person run the checks from documented prerequisites with controlled inputs and interpretable results? |
| **Enforcement** | Do local commands, CI selection, and required merge gates cover affected changes/consumers and block on failure? (A workflow file does not prove remote branch protection.) |
| **Maintenance** | Which brittle, redundant, or slow checks impede feedback, and what distinct protection must survive consolidation? |

Delegate detailed Python/React/Next.js test coverage, assertion, or pruning audits to `audit-tests`
when available and proportionate rather than duplicating its work. Separate configured, implemented,
enforced, and observed protection; distinguish retained results from fresh runs.

## Recommend and report

Follow the prioritisation, four-part report structure (`Overall assessment`, `Existing protection`,
`Recommended changes and decisions`, `Retain, defer, and limits`), and lead handoff rules in
[audit-codebase](../audit-codebase/SKILL.md#3-recommend-and-report). Group observations by root
cause, note when a verification gap actually needs an implementation repair or requirement
decision, and separate adoption proposals from repairs to accepted obligations.
