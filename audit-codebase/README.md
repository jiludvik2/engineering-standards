# Audit a codebase against engineering standards

Use `audit-codebase` to assess technical-standards gaps, verification-system credibility (coverage,
execution, repeatability, CI and merge enforcement), and structural maintainability in one
read-only review. When expressly requested, it can also record confirmed repository-local standards
policy in `AGENTS.md` without copying shared prose.

See [references/select-relevant-standards.md](references/select-relevant-standards.md) for fast
standards routing and [SKILL.md](SKILL.md) for full execution rules.

## Install or use from the checkout

From the collection root (Python 3.10+):

```sh
python3 scripts/install.py --target /absolute/path/to/project/.agents/skills
```

Or ask your agent to read `audit-codebase/SKILL.md` directly from this checkout. Installing or
reading this skill never adopts bundled standards.

## Bundle layout

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Assessment workflow (standards, verification credibility, maintainability) and 4-part report shape. |
| [references/select-relevant-standards.md](references/select-relevant-standards.md) | Fast task router for both audits and ordinary implementation. |
| [references/profiles.md](references/profiles.md) | Named opt-in adoption profiles (`Lightweight`, `Production`) with binary IN/OUT membership. |
| [references/governance.md](references/governance.md) | Applicability, pinned revisions, artifact roles/exclusions, and policy-authoring confirmation gate. |
| `references/standards/*.md` | 10 concise topic files (`design`, `domain`, `data`, `communication`, `verification`, `operations`, `documentation`, `agent-instructions`, `setup`, `technology`) pairing `AREA-R##` requirements, `AREA-A##` triggered actions, and concrete checks. |
| [references/skill-review.md](references/skill-review.md) | Standalone review criteria for skills and agent instructions. |
| [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) | Attribution and MIT license for adapted codebase-design guidance. |

## Example prompts

**Read-only codebase & standards assessment:**

> Use $audit-codebase to assess this repository against its existing rules and relevant bundled
> standards. Recommend prioritised improvements, baseline candidates, and justified retentions. Keep
> the assessment read-only.

**Focused verification-system assessment:**

> Use $audit-codebase to assess what our verification arrangement actually proves for job completion
> and billing—check coverage, execution, CI selection, and merge enforcement. Keep it read-only.

**Author confirmed policy (separate explicit request):**

> Use $audit-codebase to record the confirmed standards selection in `AGENTS.md`, pinning the source
> revision, scope, exceptions, and transitions.

For detailed Python, React, or Next.js test coverage, assertion strength, or pruning, use
[audit-tests](../audit-tests/README.md).
