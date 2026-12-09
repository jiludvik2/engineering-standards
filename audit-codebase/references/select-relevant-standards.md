# Select relevant standards

Fast task router for the `audit-codebase` standards library. For ordinary implementation, read this selector and the matching area file directly without running an audit. Named adoption profiles (`Lightweight`, `Production`) live in [profiles.md](profiles.md); opt-in applicability, pinned revisions, exclusions, and policy authoring live in [governance.md](governance.md).

## Standard areas

| Area | Profiles | Covers | File |
|---|---|---|---|
| **DESIGN** | `Production` | Enforceable boundaries, architectural linting, consolidation | [standards/design.md](standards/design.md) |
| **DOMAIN** | `Production` | Operation ownership, valid states, input validation, authn/authz & tenant isolation | [standards/domain.md](standards/domain.md) |
| **DATA** | `Production` | Atomicity, DB invariants, concurrency, migrations, recovery, retries, durable file writes & path safety | [standards/data.md](standards/data.md) |
| **COMM** | `Production` | Uncertain external outcomes, sync/async contracts, version evolution | [standards/communication.md](standards/communication.md) |
| **VERIFY** | `Lightweight` (`R03`, `R04`, `R05`, `R14`, `R18`) + `Production` (all) | Check credibility, verification cadence, LLM/stochastic evaluation, CI & merge gates, consumer checks | [standards/verification.md](standards/verification.md) |
| **OPS** | `Lightweight` (`R01`, `R05`) + `Production` (all) | Safe diagnostics, unattended failure detection, timeouts/limits/shutdown, temp files & retention, artifacts | [standards/operations.md](standards/operations.md) |
| **DOCS** | `Lightweight` (`R02`) + `Production` (all) | Supported patterns, usable READMEs, shipping doc check | [standards/documentation.md](standards/documentation.md) |
| **AGENT** | `Lightweight` + `Production` (when skills/instructions exist) | Usable skills and agent instructions | [standards/agent-instructions.md](standards/agent-instructions.md) |
| **SETUP** | `Lightweight` (`R01..05`, `R08`, `R13`) + `Production` (all) | *(Opt-in profile defaults)* Lockfiles, file/data boundaries, secrets, CVE audit, Playwright, `deslop-please` | [standards/setup.md](standards/setup.md) |
| **PY / REACT** | `Lightweight` (starter stack, `PY-R01`; `PY-R02, R04, R05` when `pyproject.toml` exists; `REACT-R02` when `tsconfig.json` exists) + `Production` (all) | *(Opt-in stack defaults)* Starter stack + Ruff, mypy, TypeScript, ESLint, pytest/`unittest`, Vitest | [standards/technology.md](standards/technology.md) |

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
## Automated checkers

Treat CLI output as mechanical evidence only. Manual inspection can support an assessment when
a tool is unavailable, but cannot satisfy an adopted requirement for automated enforcement.

- **Betterleaks** ([SETUP-R04](standards/setup.md#setup-r04), mandatory in every profile): use the [standard configuration and runner](secret-scanning.md); verify enforcement and scan coverage against that requirement.
- **`deslop-please`** (`deslop-please --json`, or `--allow <path> --json` when committed; filter by language with `--lang <rust|typescript|go|python>`; never pass `--update-allow` during read-only audits or checks): checks Rust, TypeScript/JavaScript, Go, and Python code for coupling defects (`module-cycle`, `tangle`, `field-leak`) and cohesion/size heuristics (`shallow-module`, `wide-directory`, `long-file`).
- **Optional dead-code and AST boundary sensors:** When installed during audits or refactoring, run `knip` (unused TypeScript/JavaScript files, dependencies, and exports) or `vulture` (unused Python symbols) alongside `deslop-please`, and use declarative `ast-grep` rules or linter builtins (`no-restricted-imports`, `TID251`) for repo-specific import or API restrictions ([design.md](standards/design.md#key-mechanisms-and-assessment-checks), [SETUP-A06](standards/setup.md#setup-a06)).
