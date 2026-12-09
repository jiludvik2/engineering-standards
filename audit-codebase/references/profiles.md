# Adoption profiles

Named bundles of requirements from this standards library. Every requirement in a profile is strictly **IN** or **OUT**—profiles contain no optional requirements. New profiles may be added here alongside `Lightweight` and `Production` without changing requirement IDs.

- **Uncommitted spikes:** Uncommitted experiments and throwaway prototypes live outside standards (for example, in gitignored `.scratch/`) with no profile applied.
- **How audits apply a profile:** When a repository's `AGENTS.md` (or explicit task instruction) adopts a named profile, requirements **IN** that profile (and applicable to its stack and features per [governance.md](governance.md#1-applicability-and-scope-rules)) are obligations; requirements **OUT** of that profile are not proposed as improvements unless a stated promotion trigger ([SETUP-A02](standards/setup.md#setup-a02)) applies.
- **Default when unspecified:** If neither the user request nor scoped `AGENTS.md` specifies a profile or individual standards, `audit-codebase` defaults the assessment lens to `Lightweight`, states that default upfront (noting `Production` can be selected instead), and proceeds without pausing (`SKILL.md` Stage 1 Step 3). Defaulting an audit lens never adopts a profile into `AGENTS.md`; unadopted `Lightweight` items remain `Proposal` until confirmed, while `Production`-only items stay excluded unless a [SETUP-A02](standards/setup.md#setup-a02) trigger applies.
- **Per-ID selection:** Repositories may adopt a named profile as a whole or adopt individual requirement IDs per [governance.md](governance.md#3-authoring-or-updating-repository-standards-policy).

---

## Profile summary

| Profile | Intended scope | Technology choice & locked runs | Architecture & code hygiene linters | Secret scanning | Other CI gates, CVE scanners & prod ops |
|---|---|---|---|---|---|
| **`Lightweight`** | Committed local tools, personal utilities, skills, small internal apps (interactive, trusted inputs) | **IN** (starter stack, `PY-R01`, `SETUP-R05`) | **IN** (manifest-scoped `PY-R02, R04, R05`, `REACT-R02`, `VERIFY-R03`; architecture linters **OUT**) | **IN** | **OUT** |
| **`Production`** | Shared, multi-user, unattended, or long-lived software (`SETUP-A02` target) | **IN** | **IN** | **IN** | **IN** |

---

<a id="lightweight"></a>
## `Lightweight`

For committed repositories or components that are kept and reused locally by you or your agents on trusted inputs, where reproducible setup, standard stack choice, clear errors, and honest docs matter, with mandatory secret scanning, suppression hygiene, and manifest-scoped core static checks, but without architectural linters, production CI gates, or runtime production safeguards.

- **IN:**
  - **Technology choice & locked execution:** Standard starter stack in [technology.md#default-starter-stack](standards/technology.md#default-starter-stack) when building matching new components (Python + `uv`, plus FastAPI/Uvicorn/Pydantic/HTTPX when building HTTP APIs; Node.js + `npm` + TypeScript/React/Vite or Next.js when building web frontends), default browser and web-retrieval tools in [setup.md#default-browser-retrieval-tools](standards/setup.md#default-browser-retrieval-tools) when browser verification or web scraping applies, [PY-R01](standards/technology.md#py-r01) (with zero-dependency stdlib carve-out), and [SETUP-R05](standards/setup.md#setup-r05).
  - **Manifest-scoped core static hygiene:** When `pyproject.toml` applies, [PY-R02](standards/technology.md#py-r02) (Ruff lint and format), [PY-R04](standards/technology.md#py-r04) (Ruff bug/AI baseline), and [PY-R05](standards/technology.md#py-r05) (strict `mypy`); zero-dependency stdlib scripts without `pyproject.toml` remain exempt. When `tsconfig.json` applies, [REACT-R02](standards/technology.md#react-r02) (strict `tsc --noEmit` with `noUncheckedIndexedAccess`).
  - **Setup, file & credential hygiene:** [SETUP-R01](standards/setup.md#setup-r01) (declared dependencies or runtime version), [SETUP-R02](standards/setup.md#setup-r02) (committed lockfiles when dependencies apply), [SETUP-R03](standards/setup.md#setup-r03) (reproducible run command), [SETUP-R04](standards/setup.md#setup-r04) (no secrets or hardcoded local user-home paths in source control; mandatory Betterleaks scanning, blocking in existing CI or before delivery when CI is absent), [SETUP-R08](standards/setup.md#setup-r08) (focused check supporting the claimed result), [SETUP-R13](standards/setup.md#setup-r13) (code, ephemeral, and durable data boundaries; no tracked gitignored files).
  - **Usability, diagnostics & temp files:** [DOCS-R02](standards/documentation.md#docs-r02) (usable repository guidance), [AGENT-R01](standards/agent-instructions.md#agent-r01) (when the scope contains skills or agent instructions), [OPS-R01](standards/operations.md#ops-r01) (useful, safe diagnostics), [OPS-R05](standards/operations.md#ops-r05) (scoped temp files, restrictive state permissions, retention/cleanup).
  - **Verification honesty:** [VERIFY-R03](standards/verification.md#verify-r03) (no bare suppressions; narrow justified exceptions), [VERIFY-R04](standards/verification.md#verify-r04) (checks suited to claims), [VERIFY-R05](standards/verification.md#verify-r05) (independent expected results), [VERIFY-R14](standards/verification.md#verify-r14) (complete and current verification instructions), [VERIFY-R18](standards/verification.md#verify-r18) (when the scope evaluates model-backed, agentic, or stochastic behavior).
- **OUT:**
  - Architecture enforcement, test/build stack rules, and repository-wide hygiene checkers: [DESIGN-R01..02](standards/design.md#design-r01), [SETUP-R10](standards/setup.md#setup-r10), [PY-R03](standards/technology.md#py-r03), [PY-R06](standards/technology.md#py-r06), [REACT-R03..05](standards/technology.md#react-r03).
  - Other blocking CI, merge gates, browser suites, and dependency vulnerability scanners: [VERIFY-R01..02](standards/verification.md#verify-r01), [VERIFY-R06..08](standards/verification.md#verify-r06), [VERIFY-R11..12](standards/verification.md#verify-r11), [SETUP-R09](standards/setup.md#setup-r09), [SETUP-R12](standards/setup.md#setup-r12). Secret scanning under `SETUP-R04` and suppression hygiene under `VERIFY-R03` remain **IN**.
  - Production service, persistence, communication, and narrative-doc safeguards: [OPS-R02..04](standards/operations.md#ops-r02), [DOMAIN](standards/domain.md), [DATA](standards/data.md), [COMM](standards/communication.md), [DOCS-R01](standards/documentation.md#docs-r01).
- **Promotion trigger ([SETUP-A02](standards/setup.md#setup-a02)):** Promote to `Production` if the component accepts untrusted or multi-tenant input, runs unattended, owns shared durable state or external compatibility contracts, or grows into multi-author maintenance.

---

<a id="production"></a>
## `Production`

For shared, multi-user, unattended, or long-lived software, and the promotion target for `Lightweight` components under [SETUP-A02](standards/setup.md#setup-a02).

- **IN:** All `Lightweight` requirements plus every applicable requirement across [DESIGN](standards/design.md), [DOMAIN](standards/domain.md), [DATA](standards/data.md), [COMM](standards/communication.md), [VERIFY](standards/verification.md), [OPS](standards/operations.md), [DOCS](standards/documentation.md), [AGENT](standards/agent-instructions.md), [SETUP](standards/setup.md) (including `SETUP-R09`, `SETUP-R10`, and `SETUP-R12`; mandatory secret scanning under `SETUP-R04` is inherited from `Lightweight`), and [PY / REACT](standards/technology.md), subject to stack and feature applicability in [governance.md](governance.md#1-applicability-and-scope-rules).
- **OUT:** None (beyond stack/feature non-applicability and explicitly recorded exceptions).

---

## Recording a profile in `AGENTS.md`

Record the profile name, pinned source revision, component scope, and any explicit exceptions in the repository's `AGENTS.md` (after confirmation per [governance.md#confirm-proposed-adoption](governance.md#confirm-proposed-adoption)):

```markdown
- **Standards profile:** `Lightweight` (`audit-codebase/references/profiles.md#lightweight`, pinned to `<repo>@<commit-sha>`). Scope: `<components>`. Promote to `Production` (`SETUP-A02`) if exposed to untrusted input, unattended execution, or shared compatibility contracts.
```
