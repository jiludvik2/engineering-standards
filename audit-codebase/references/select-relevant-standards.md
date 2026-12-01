# Select relevant standards

Fast task router for the `audit-codebase` standards library. For ordinary implementation, read this selector and the needed area file directly without running an audit.

**Key rule:** Installing, reading, or assessing this library does **not** adopt it. Repository `AGENTS.md` (or an explicit task instruction) defines adopted requirements, pinned source revision, exceptions, and transitions. For multi-component scope, artifact roles, exclusions, and policy authoring, see [governance.md](governance.md).

## Standard areas

| Area | Covers | File |
|---|---|---|
| **DESIGN** | Enforceable boundaries, dependency checks, consolidation | [standards/design.md](standards/design.md) |
| **DOMAIN** | Operation ownership, valid states, input validation | [standards/domain.md](standards/domain.md) |
| **DATA** | Atomicity, DB invariants, concurrency, migrations, recovery, retries | [standards/data.md](standards/data.md) |
| **COMM** | Uncertain external outcomes, sync/async contracts, version evolution | [standards/communication.md](standards/communication.md) |
| **VERIFY** | Check scope/credibility, CI & merge gates, consumer verification | [standards/verification.md](standards/verification.md) |
| **OPS** | Safe diagnostics, unattended failure detection, artifact checks | [standards/operations.md](standards/operations.md) |
| **DOCS** | Supported patterns, usable READMEs, shipping doc check | [standards/documentation.md](standards/documentation.md) |
| **AGENT** | Usable skills and agent instructions | [standards/agent-instructions.md](standards/agent-instructions.md) |
| **SETUP** | *(Opt-in new-repo defaults)* Lockfiles, secret scanning, Playwright, Scrapling, `deslop-please` | [standards/setup.md](standards/setup.md) |
| **PY / JS / REACT** | *(Opt-in stack defaults)* uv, Ruff, mypy, FastAPI, TypeScript, ESLint, Vitest | [standards/technology.md](standards/technology.md) |

## Task lookup

Read only the matching area file(s) and sections within adopted or instructed scope (do not recursively load every linked citation). When `deslop-please` is installed, run `deslop-please --json` (with `--allow <path>` when committed) on Rust, TypeScript/JavaScript, Go, or Python subjects for architectural lints (`module-cycle`, `tangle`, `field-leak`, `shallow-module`, `wide-directory`, `long-file`).

| Task or concern | Load |
|---|---|
| Broad standards, maintainability, or verification audit | [SKILL.md](../SKILL.md) + relevant area files |
| Business operation, callers, domain values, or input validation | [domain.md](standards/domain.md), [verification.md](standards/verification.md#verify-a03) |
| Module boundaries, dependency rules, or structural consolidation | [design.md](standards/design.md), [domain.md](standards/domain.md#domain-r01), [verification.md](standards/verification.md#replace-tests-after-consolidation) |
| Stored state, concurrency, retries, migrations, or recovery | [data.md](standards/data.md), [communication.md](standards/communication.md#comm-r01) |
| Component APIs, async workers, queues, or version compatibility | [communication.md](standards/communication.md), [data.md](standards/data.md#data-r08) |
| Checks, suppressions, CI gates, branch protection, or consumer verification | [verification.md](standards/verification.md) |
| Failure diagnostics, unattended jobs, or packaged/installed artifacts | [operations.md](standards/operations.md) |
| Repository documentation or README maintenance | [documentation.md](standards/documentation.md) |
| Skills or agent instructions | [agent-instructions.md](standards/agent-instructions.md), [skill-review.md](skill-review.md) |
| New-repo setup, spike promotion, lockfiles, secrets, or stack defaults | [setup.md](standards/setup.md), [technology.md](standards/technology.md) |
| Record or update repository-local standards policy | [governance.md](governance.md#3-authoring-or-updating-repository-standards-policy) |
