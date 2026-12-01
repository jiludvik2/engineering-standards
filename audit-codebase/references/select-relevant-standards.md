# Select relevant standards

Fast task router for the `audit-codebase` standards library. For ordinary implementation, read this selector and the matching area file directly without running an audit. Named adoption profiles (`Lightweight`, `Production`) live in [profiles.md](profiles.md); opt-in applicability, pinned revisions, exclusions, and policy authoring live in [governance.md](governance.md).

## Standard areas

| Area | Covers | File |
|---|---|---|
| **DESIGN** | Enforceable boundaries, architectural linting, consolidation | [standards/design.md](standards/design.md) |
| **DOMAIN** | Operation ownership, valid states, input validation, authn/authz & tenant isolation | [standards/domain.md](standards/domain.md) |
| **DATA** | Atomicity, DB invariants, concurrency, migrations, recovery, retries, durable file writes & path safety | [standards/data.md](standards/data.md) |
| **COMM** | Uncertain external outcomes, sync/async contracts, version evolution | [standards/communication.md](standards/communication.md) |
| **VERIFY** | Check credibility, verification cadence, CI & merge gates, consumer checks | [standards/verification.md](standards/verification.md) |
| **OPS** | Safe diagnostics, unattended failure detection, timeouts/limits/shutdown, temp files & retention, artifacts | [standards/operations.md](standards/operations.md) |
| **DOCS** | Supported patterns, usable READMEs, shipping doc check | [standards/documentation.md](standards/documentation.md) |
| **AGENT** | Usable skills and agent instructions | [standards/agent-instructions.md](standards/agent-instructions.md) |
| **SETUP** | *(Opt-in profile defaults)* Lockfiles, file/data boundaries, secrets, CVE audit, Playwright, `deslop-please` | [standards/setup.md](standards/setup.md) |
| **PY / REACT** | *(Opt-in stack defaults)* Starter stack + Ruff, mypy, TypeScript, ESLint, pytest, Vitest | [standards/technology.md](standards/technology.md) |

## Task lookup

Read only the matching area file(s) and sections within adopted or instructed scope (do not recursively load every linked citation).

| Task or concern | Load |
|---|---|
| Broad standards, maintainability, or verification audit | [SKILL.md](../SKILL.md) + relevant area files |
| Business operation, callers, domain values, input validation, or authz/tenant isolation | [domain.md](standards/domain.md), [verification.md](standards/verification.md#verify-a03) |
| Module boundaries, dependency rules, or structural consolidation | [design.md](standards/design.md), [domain.md](standards/domain.md#domain-r01), [verification.md](standards/verification.md#replace-tests-after-consolidation) |
| Stored state, concurrency, retries, migrations, or recovery | [data.md](standards/data.md), [communication.md](standards/communication.md#comm-r01) |
| File management (code/data layout, temp files, atomic writes, path safety) | [setup.md](standards/setup.md#setup-r13), [operations.md](standards/operations.md#ops-r05), [data.md](standards/data.md#data-r13) |
| Component APIs, async workers, queues, or version compatibility | [communication.md](standards/communication.md), [data.md](standards/data.md#data-r08) |
| Checks, verification cadence, suppressions, CI gates, or consumer verification | [verification.md](standards/verification.md) |
| Failure diagnostics, timeouts/limits/shutdown, unattended jobs, or installed artifacts | [operations.md](standards/operations.md) |
| Repository documentation or README maintenance | [documentation.md](standards/documentation.md) |
| Skills or agent instructions | [agent-instructions.md](standards/agent-instructions.md), [skill-review.md](skill-review.md) |
| Profile selection (`Lightweight` vs. `Production`), promotion, lockfiles, secrets, CVE audits, or stack defaults | [profiles.md](profiles.md), [setup.md](standards/setup.md), [technology.md](standards/technology.md) |
| Record or update repository-local standards policy | [governance.md](governance.md#3-authoring-or-updating-repository-standards-policy) |

<a id="automated-checkers"></a>
## Automated checkers *(optional when installed; Pre-PR / CI / audits)*

Treat CLI output as mechanical evidence only and fall back to manual inspection when unavailable:

- **`deslop-please`** (`deslop-please --json`, or `--allow <path> --json` when committed; filter by language with `--lang <rust|typescript|go|python>`; never pass `--update-allow` during read-only audits or checks): checks Rust, TypeScript/JavaScript, Go, and Python code for coupling defects (`module-cycle`, `tangle`, `field-leak`) and cohesion/size heuristics (`shallow-module`, `wide-directory`, `long-file`).
