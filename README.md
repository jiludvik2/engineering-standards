# Improve a codebase with engineering standards

Coding agents copy the patterns they find. Repeated fixes and manual review become costly when a
codebase makes the same mistakes easy to repeat. This library turns recurring mistakes into enforceable architecture, types, and credible verification,
reserving prose and human review for judgment.

## Choose the right skill

- **[`audit-codebase`](audit-codebase/README.md)** assesses technical-standards compliance,
  verification-system credibility (coverage, execution, repeatability, CI and merge enforcement),
  and standards-aligned maintainability in an impact-first, read-only review. It also authors
  confirmed repository-local standards policy in `AGENTS.md` when expressly requested.
- **[`audit-tests`](audit-tests/README.md)** audits bounded test suites across any language or
  framework (with deep Python, React, and Next.js guides) for behavioral coverage, assertion
  strength, reliability, and coherent pruning of low-value tests.

For ordinary coding, read the
[standards selector](audit-codebase/references/select-relevant-standards.md) directly alongside the
repository's `AGENTS.md` without running an audit. Installing or reading these skills never adopts
the bundled standards.

For secret detection, use the copyable [Betterleaks baseline](audit-codebase/references/secret-scanning.md),
including the pinned scanner version, local hook commands, and CI guidance.

## Requirements and installation

Use a coding agent that can read local skill instructions and repository files. Python 3.10 or
later is needed only for the included installer and maintenance checks. Assessment uses the target
repository's existing tools. No other skill collection or external Python package is required.

From this repository's root:

```sh
python3 scripts/install.py --target /absolute/path/to/project/.agents/skills
```

The installer copies both complete skill directories (`audit-codebase` and `audit-tests`). Choose
the skill location supported by your agent. It refuses existing destinations and leaves their
contents unchanged. To update, back up or remove old copies deliberately before installing again.
Installed copies work without the source checkout.

Alternatively, ask your agent to read `audit-codebase/SKILL.md` or `audit-tests/SKILL.md` directly
from this checkout.

## Typical workflow

1. **Assess:** Ask `audit-codebase` for a read-only codebase, standards, or verification-system
   assessment (or `audit-tests` for a focused test suite audit).
2. **Adopt (optional):** Confirm any proposed baseline explicitly, then ask `audit-codebase` to
   record pinned requirement IDs (`AREA-R##`), source revision, scope, exceptions, and transitions
   in `AGENTS.md` (see [governance.md](audit-codebase/references/governance.md)).
3. **Repair:** Fix selected findings through your normal engineering workflow, referencing
   `AGENTS.md` and the relevant area files under `audit-codebase/references/standards/`.

## Maintain or share the collection

The two skill directories form the portable bundle. Keep their relative layout when copying them.
See [contributor checks](CONTRIBUTING.md) for validation and [source history](ORIGIN.md) for the
transformation and licensing. Requirement IDs (`AREA-R##` and `AREA-A##`) remain stable; review and
accept a new source revision explicitly before replacing an existing repository's pinned baseline.
