# Improve a codebase with engineering standards

Coding agents copy the patterns they find. Repeated fixes and manual review become costly when a codebase makes the same mistakes easy to repeat.
The [engineering standards methodology](audit-codebase/methodology.md) describes how to improve that environment:

- Put important rules into architecture, APIs, and types so agents have fewer ways to produce invalid behaviour.
- Turn recurring corrections into automated checks that catch the next instance.
- Use runtime and formal verification to check intended behaviour and invariants. Reserve prose and human review for decisions that need judgment.

Use these skills to assess where protection is missing, agree on a standards baseline, and apply it during changes. The aim is to prevent recurring defects and reduce the effort needed to change the code safely.

## Understand the standards

The [standards library](audit-codebase/references/select-relevant-standards.md) describes the properties to protect and the practices that support them. It covers design boundaries, domain operations, data and recovery, component communication, verification, documentation, and development tooling.

The library separates requirements, actions that apply under stated conditions, and methods that explain possible implementations. For example, a requirement can protect valid domain states, while a method explains how types or a shared operation can enforce that rule.
Your repository selects the requirements and source revision it adopts. Installing the skills does not adopt the library.

## Choose the right skill

- Use [audit-codebase](audit-codebase/README.md) to assess standards gaps and opportunities to simplify structure, interfaces, and tests. It returns prioritised recommendations, including what to retain. It can also record an agreed standards policy when requested.
- Use [audit-verification](audit-verification/README.md) to find what your checking arrangement actually proves. It traces important outcomes through checks, execution, CI, and merge enforcement, exposing gaps that a green suite can conceal.
- Use [audit-tests](audit-tests/README.md) for detailed questions about a bounded Python, React, or Next.js suite's coverage, assertions, reliability, or redundant tests. It asks which plausible defect each test detects. Request fixes or pruning explicitly.
- Use [apply-repo-standards](apply-repo-standards/README.md) during implementation and review. It selects the adopted rules relevant to the change, carries them into delegated work, and checks the affected results without starting another audit.

## Requirements and installation

Use a coding agent that can read local skill instructions and repository files. Python 3.10 or
later is needed only for the included installer and maintenance checks. Assessment uses the target
repository's existing tools. No other skill collection or external Python package is required.

From this repository's root:

```sh
python3 scripts/install.py --target /absolute/path/to/project/.agents/skills
```

The installer copies all four complete skill directories. Choose the skill location supported by
your agent. It refuses existing destinations and leaves their contents unchanged. To update,
back up or remove the old copies deliberately before installing again. If copying is interrupted,
inspect partial copies before retrying. Restart your agent session
if needed to refresh discovery. Installed copies work without the source checkout.

Alternatively, ask your agent to read a skill's `SKILL.md` directly from this checkout. Examples
use `$skill-name`; use the invocation syntax your agent supports. Installation does not adopt
standards or activate them in another repository.

## Establish your repository's baseline

Ask for an assessment before choosing a new baseline:

> Use audit-codebase to assess this repository against its existing rules and relevant bundled standards. Recommend a baseline, worthwhile improvements, and justified exceptions. Explain the benefits, disruption, and evidence gaps. Keep the assessment read-only.

Choose which proposals to adopt, including requirements needing further work, with any transition period or exception. Then request policy authoring:

> Record the standards selection I confirmed in this repository's AGENTS.md or its referenced policy. Include the source revision, requirement references, component scope, exceptions, and transitions. Distinguish required checks from checks already implemented and verified.

The policy references shared standards rather than copying their text. A pinned source revision keeps the agreed baseline stable as the shared library changes.
See the [standards policy guide](audit-codebase/references/update-repo-standards.md) for details.

## Improve the codebase and its protection

Select a consequential finding and authorise its repair through your normal implementation workflow.
For example, consolidate a business rule that callers implement differently. Use `audit-verification` to investigate missing failure-path checks, or `audit-tests` to remove duplicate tests while preserving distinct protection.

Activate `apply-repo-standards` in the consuming repository's `AGENTS.md`:

> For implementation, refactoring, verification, and review, use apply-repo-standards with this repository's selected standards and recorded source revision.

Keep your existing delivery workflow and required checks. Assessment, adoption, and implementation are separate decisions.

## Refine the standards as the repository changes

Revisit the affected scope after recurring defects, substantial changes, or a proposed shared-library update.
Ask `audit-codebase` to compare the current baseline with the new evidence and recommend additions, revisions, or justified retention.
Confirm changes before recording a new selection or source revision. Recheck the affected behaviour and protection after implementation.
A policy update alone does not establish conformance.

## Maintain or share the collection

The four skill directories form the portable bundle. Keep their relative layout when copying them.
See [contributor checks](CONTRIBUTING.md) for validation and [source history](ORIGIN.md) for the
transformation and licensing. The library's requirement IDs remain stable, but its procedural
references have changed. Existing adopted revisions remain unchanged. Review and accept this
source revision explicitly before using it as a replacement for a prior baseline.
