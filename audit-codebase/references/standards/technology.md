# Technology defaults (Python, JavaScript, React)

Opt-in stack defaults for adopted [profiles](../profiles.md) (`Lightweight` and `Production`); apply only when explicitly adopted or instructed per [governance](../governance.md).

<a id="default-starter-stack"></a>
## Default starter stack *(mandatory in `Lightweight` and `Production` profiles when building matching components)*
- **Python:** Python + `uv` (`uv run`, `uv add`, `uv sync`, `uvx`, subject to the zero-dependency stdlib carve-out in `PY-R01`). Use FastAPI + Uvicorn + Pydantic + HTTPX when building new web APIs (not imposed on CLI-only, library-only, or skill-only packages; also apply [DOMAIN-R01, R05, R08](domain.md#domain-r01) under `Production`).
- **JavaScript / TypeScript / React:** Node.js + npm; use TypeScript + React with Vite when building new client-rendered web frontends alongside a separate API (or Next.js when routing or SSR warrants it; not imposed on Python-only or non-web repositories).

## Python checking *(`PY-R01` in `Lightweight` and `Production`; `PY-R02..06` in `Production` with [VERIFY-R02, R03, R07](verification.md#verify-r02))*
- <a id="py-r01"></a>**PY-R01. Execution and dependencies:** Use `uv` with locked execution ([SETUP-R05](setup.md#setup-r05)) whenever third-party Python packages or locked external tools are used. Zero-dependency Python standard-library scripts and packages that document their minimum Python version satisfy `PY-R01`, `SETUP-R01`, `SETUP-R02`, and `SETUP-R05` without `pyproject.toml` or `uv.lock`.
- <a id="py-r02"></a>**PY-R02. Linting and formatting:** Use Ruff to lint and format Python code (keep check and fix commands separate per [VERIFY-R06](verification.md#verify-r06)).
- <a id="py-r03"></a>**PY-R03. Behaviour testing:** Run `pytest` over documented Python paths (zero-dependency standard-library Python packages may use `python3 -m unittest`).
- <a id="py-r04"></a>**PY-R04. Required Ruff bug checks:** Run Ruff lint and format checks over documented paths with `RUF006` (discarded background tasks) enabled; also enable `PLE1205` and `PLE1206` when the codebase uses stdlib `%`-style `logging`:
  ```toml
  [tool.ruff.lint]
  extend-select = ["RUF006"]
  ```
- <a id="py-r05"></a>**PY-R05. Static type checking:** Run `mypy` in strict mode over documented Python paths.
- <a id="py-r06"></a>**PY-R06. Pydantic typing:** When Python code uses Pydantic, enable `pydantic.mypy` (do not add Pydantic solely for the plugin).

## React / TypeScript checking *(`Production` profile; also apply [VERIFY-R02, R03, R07](verification.md#verify-r02))*
- <a id="react-r02"></a>**REACT-R02. Separate strict type check:** Run `tsc --noEmit --project tsconfig.json` over documented TypeScript/React paths with `"strict": true` (check for weakening per-file overrides).
- <a id="react-r03"></a>**REACT-R03. Type-aware linting:** Run ESLint with `typescript-eslint` type information over documented paths, enforcing:
  ```js
  rules: {
    '@typescript-eslint/no-floating-promises': ['error', { ignoreVoid: false }],
    '@typescript-eslint/no-misused-promises': ['error', { checksVoidReturn: true }],
  }
  ```
  Await/return owned promises or handle rejection explicitly; bare `void op()` does not handle rejection, and do not disable JSX promise checks wholesale.
- <a id="react-r04"></a>**REACT-R04. Production build:** Produce a production build artifact.
- <a id="react-r05"></a>**REACT-R05. Logic & UI behaviour tests:** Use Vitest and Testing Library for meaningful logic and component behaviour tests.

## Assessment checks
- Run `deslop-please` when installed (see [automated checkers](../select-relevant-standards.md#automated-checkers)).
- Trace documented commands to effective paths, discovery, strictness, and loaded plugins (`pydantic.mypy`, `typescript-eslint` `projectService`)—a declared package or rule does not prove coverage or execution.
- A production build or passing Vitest count does not establish user behaviour or browser journeys ([SETUP-R09](setup.md#setup-r09)).
- Importing FastAPI/Pydantic/HTTPX does not establish validation, authorization, response meaning, or domain ownership; inspect real routes and error paths.
