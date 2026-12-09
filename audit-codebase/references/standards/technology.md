# Technology defaults (Python, JavaScript, React)

Opt-in stack defaults for adopted [profiles](../profiles.md) (`Lightweight` and `Production`); apply only when explicitly adopted or instructed per [governance](../governance.md).

<a id="default-starter-stack"></a>
## Default starter stack *(mandatory in `Lightweight` and `Production` profiles when building matching components)*
- **Python:** Python + `uv` (`uv run`, `uv add`, `uv sync`, `uvx`, subject to the zero-dependency stdlib carve-out in `PY-R01`). Use FastAPI + Uvicorn + Pydantic + HTTPX when building new web APIs (not imposed on CLI-only, library-only, or skill-only packages; also apply [DOMAIN-R01, R05, R08](domain.md#domain-r01) under `Production`).
- **JavaScript / TypeScript / React:** Node.js + npm; use TypeScript + React with Vite when building new client-rendered web frontends alongside a separate API (or Next.js when routing or SSR warrants it; not imposed on Python-only or non-web repositories).

## Python checking *(`PY-R01`, plus `PY-R02`, `PY-R04`, `PY-R05` when `pyproject.toml` exists, in `Lightweight`; `PY-R02..06` in `Production`; zero-dependency stdlib scripts without `pyproject.toml` remain exempt under `Lightweight`; also apply [VERIFY-R02, R03, R07](verification.md#verify-r02))*
- <a id="py-r01"></a>**PY-R01. Execution and dependencies:** Use `uv` with locked execution ([SETUP-R05](setup.md#setup-r05)) whenever third-party Python packages or locked external tools are used. Zero-dependency Python standard-library scripts and packages that document their minimum Python version satisfy `PY-R01`, `SETUP-R01`, `SETUP-R02`, and `SETUP-R05` without `pyproject.toml` or `uv.lock`.
- <a id="py-r02"></a>**PY-R02. Linting and formatting:** Use Ruff to lint and format Python code (keep check and fix commands separate per [VERIFY-R06](verification.md#verify-r06)).
- <a id="py-r03"></a>**PY-R03. Behaviour testing:** Run `pytest` over documented Python paths (zero-dependency standard-library Python packages may use `python3 -m unittest`).
- <a id="py-r04"></a>**PY-R04. Required Ruff bug and AI-anti-pattern checks:** Run Ruff lint and format checks over documented paths with the 10-rule baseline enabled (`B`, `BLE001`, `C901`, `E722`, `PGH003`, `PGH004`, `RUF006`, `RUF100`, `S110`, `S112`) and `[tool.ruff.lint.mccabe]` `max-complexity = 15`. Also enable `ASYNC` when async code exists, and `PLE1205` and `PLE1206` when the codebase uses stdlib `%`-style `logging`. Do not enforce hard function or file line-count caps; use `C901` for branching complexity and `deslop-please` for cohesion signals ([SETUP-R10](setup.md#setup-r10)).
  ```toml
  [tool.ruff.lint]
  extend-select = ["B", "BLE001", "C901", "E722", "PGH003", "PGH004", "RUF006", "RUF100", "S110", "S112"]

  [tool.ruff.lint.mccabe]
  max-complexity = 15
  ```
- <a id="py-r05"></a>**PY-R05. Static type checking:** Run `mypy` over documented Python paths with `strict = true` and `warn_unused_ignores = true`. Avoid bypassing strict checking with casual `typing.cast(...)` calls or unvalidated `Any` at internal boundaries; parse external inputs at the boundary ([DOMAIN-R05](domain.md#domain-r05)).
- <a id="py-r06"></a>**PY-R06. Pydantic typing:** When Python code uses Pydantic, enable `pydantic.mypy` (do not add Pydantic solely for the plugin).

## React / TypeScript checking *(`REACT-R02` in `Lightweight` when `tsconfig.json` exists; `REACT-R02..05` in `Production`; also apply [VERIFY-R02, R03, R07](verification.md#verify-r02))*
- <a id="react-r02"></a>**REACT-R02. Separate strict type check:** Run `tsc --noEmit --project tsconfig.json` over documented TypeScript/React paths with `"strict": true` and `"noUncheckedIndexedAccess": true` (check for weakening per-file overrides or `tsconfig.*` extensions). Evaluate `"exactOptionalPropertyTypes": true` separately per codebase.
- <a id="react-r03"></a>**REACT-R03. Type-aware linting:** Run ESLint with `typescript-eslint` type information over documented paths, enforcing:
  ```js
  export default [
    {
      linterOptions: {
        reportUnusedDisableDirectives: 'error',
      },
      rules: {
        '@typescript-eslint/no-floating-promises': ['error', { ignoreVoid: false }],
        '@typescript-eslint/no-misused-promises': ['error', { checksVoidReturn: true }],
        '@typescript-eslint/no-explicit-any': 'error',
        '@typescript-eslint/no-unsafe-argument': 'error',
        '@typescript-eslint/no-unsafe-assignment': 'error',
        '@typescript-eslint/no-unsafe-call': 'error',
        '@typescript-eslint/no-unsafe-member-access': 'error',
        '@typescript-eslint/no-unsafe-return': 'error',
        '@typescript-eslint/no-non-null-assertion': 'error',
        '@typescript-eslint/switch-exhaustiveness-check': 'error',
        '@typescript-eslint/only-throw-error': 'error',
        'no-empty': 'error',
      },
    },
  ];
  ```
  Await or return owned promises or handle rejection explicitly; bare `void op()` does not handle rejection, and do not disable JSX promise checks wholesale. Require descriptions on suppressions (for example, `@typescript-eslint/ban-ts-comment` with `'ts-expect-error': 'allow-with-description'` and `@eslint-community/eslint-comments/require-description`, banning `@ts-ignore` and `@ts-nocheck` per [VERIFY-R03](verification.md#verify-r03)). Bound branching complexity with `sonarjs/cognitive-complexity` (around 15 to 20) or `complexity` + `max-depth` rather than hard function or file line-count caps, and validate unknown inputs at boundaries with a runtime schema (such as Zod or Valibot) instead of `as` casts.
- <a id="react-r04"></a>**REACT-R04. Production build:** Produce a production build artifact.
- <a id="react-r05"></a>**REACT-R05. Logic & UI behaviour tests:** Use Vitest and Testing Library for meaningful logic and component behaviour tests.

## Assessment checks
- Run `deslop-please` when installed (see [automated checkers](../select-relevant-standards.md#automated-checkers)).
- Trace documented commands to effective paths, discovery, strictness, and loaded plugins (`pydantic.mypy`, `typescript-eslint` `projectService`)—a declared package or rule does not prove coverage or execution.
- A production build or passing Vitest count does not establish user behaviour or browser journeys ([SETUP-R09](setup.md#setup-r09)).
- Importing FastAPI/Pydantic/HTTPX does not establish validation, authorization, response meaning, or domain ownership; inspect real routes and error paths.
