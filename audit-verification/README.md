# Assess what your checks actually prove

Use `audit-verification` to assess whether a repository or subsystem's verification protects its
important outcomes. It examines coverage, evidence, repeatability, execution, enforcement, and
maintenance burden together.

Its value is connecting claims to actual protection. A test can pass while bypassing the relevant
boundary, a wrapper can hide failure, or CI can run a check without making it a merge requirement.
The assessment distinguishes configured, implemented, enforced, and observed protection.
See the [engineering standards methodology](../audit-codebase/methodology.md) for the wider approach.

## Install or use from the checkout

From this repository's root, with Python 3.10 or later:

```sh
python3 scripts/install.py --target /absolute/path/to/project/.agents/skills
```

The installer copies all four skills and their library. It refuses existing destinations.
Keep or back up an existing installation before replacing it. Installed copies work without
this checkout. Restart your agent session to refresh discovery. Installation does not adopt standards.

Without installation, ask the agent to read `audit-verification/SKILL.md` from this checkout.
Use the skill invocation syntax supported by your agent. The examples below use `$skill-name`.

## Request an assessment

Name the repository, subsystem, or verification concern. Supply accepted outcomes and known
constraints where available. The skill reads governing instructions and checking policy, traces
important outcomes through implementation and checks, and uses bounded existing checks or safe
probes when they resolve material uncertainty.

For an outcome-focused assessment:

> Use $audit-verification to assess protection for job completion and cancellation. Determine
> what our current checks establish, which consequential outcomes remain unsupported, and which
> improvement would add the most useful protection. Keep the assessment read-only.

For execution and enforcement:

> Use $audit-verification to assess whether the billing checks run for the intended changes and
> whether their failures block delivery as required. Inspect selection, wrappers, CI, and available
> merge settings. Report unavailable settings as unverified.

Expect an overall assessment, relevant existing protection, prioritised changes and decisions,
and material retention choices and limits. Recommendations explain the affected outcome,
evidence, additional benefit, likely effort, and constraints to preserve. Retaining credible
existing checks is a valid recommendation.

## Take recommendations into implementation

The assessment is read-only. It can use safe disposable probes, but does not edit source, tests,
policy, CI, branch protection, installations, or project records. A report is saved only when
requested. It does not install dependencies, use credentials, mutate live systems, or incur
material external cost.

Select the findings to pursue and authorize implementation through your active workflow.
For detailed Python, React, or Next.js test questions, use
[audit-tests](../audit-tests/README.md). For a broader structural and standards assessment, use
[audit-codebase](../audit-codebase/README.md). Use
[apply-repo-standards](../apply-repo-standards/README.md) during an authorized change.

This skill does not build runtime drivers or formal models, adopt standards, or require every
suite to run. Source inspection, retained results, and fresh execution support different claims.
See [the complete instructions](SKILL.md) for the assessment and reporting procedure.
