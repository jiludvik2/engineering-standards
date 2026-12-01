# Technology defaults (Python, JavaScript, React)

Opt-in stack defaults for new repositories (and spike promotion). Apply **only** when explicitly adopted or instructed, retaining language and purpose conditions; existing repositories keep established tools unless adoption is requested. See [governance](../governance.md).

## Python

### Runtime & development tools *(new repos, incl. spikes)*
- <a id="py-r01"></a>**PY-R01. Execution & dependencies:** Use Python and `uv` (`uv run`, `uv add`, `uv sync`, `uvx`).
- <a id="py-r02"></a>**PY-R02. Linting & formatting:** Use Ruff to lint and format Python code (keep check and fix commands separate per [VERIFY-R06](verification.md#verify-r06)).

### Production checking *(new-repo production / promotion; also apply [VERIFY-R02, R03, R07](verification.md#verify-r02))*
- <a id="py-r03"></a>**PY-R03. Behaviour testing:** Run `pytest` over documented Python paths.
- <a id="py-r04"></a>**PY-R04. Lint & format checks:** Run Ruff lint and format checks over documented paths with `RUF006` (discarded background tasks), `PLE1205`, and `PLE1206` (logging format arg mismatches) enabled:
  ```toml
  [tool.ruff.lint]
  extend-select = ["RUF006", "PLE1205", "PLE1206"]
  ```
- <a id="py-r05"></a>**PY-R05. Static type checking:** Run `mypy` in strict mode over documented Python paths.
- <a id="py-r06"></a>**PY-R06. Pydantic typing:** When Python code uses Pydantic, enable `pydantic.mypy` (do not add Pydantic solely for the plugin).

### Python web APIs *(new-repo opt-in; also apply [DOMAIN-R01](domain.md#domain-r01))*
- <a id="py-r07"></a>**PY-R07. HTTP API:** Use FastAPI.
- <a id="py-r08"></a>**PY-R08. Serving:** Serve with Uvicorn.
- <a id="py-r09"></a>**PY-R09. Validation & responses:** Use Pydantic for incoming validation and response models.
- <a id="py-r10"></a>**PY-R10. HTTP client & API tests:** Use HTTPX for outbound HTTP requests and compatible API tests.

## JavaScript *(new-repo opt-in)*
- <a id="js-r01"></a>**JS-R01. Tool execution:** Use Node.js.
- <a id="js-r02"></a>**JS-R02. Dependencies:** Use npm.

## React

### Production checking *(new-repo production / promotion; also apply [VERIFY-R02, R03, R07](verification.md#verify-r02))*
- <a id="react-r01"></a>**REACT-R01. TypeScript:** Write React code in TypeScript.
- <a id="react-r02"></a>**REACT-R02. Separate type check:** Run `tsc --noEmit --project tsconfig.json` over documented paths with `"strict": true` (check for weakening per-file overrides).
- <a id="react-r03"></a>**REACT-R03. Type-aware linting:** Run ESLint with `typescript-eslint` type information over documented React paths, enforcing:
  ```js
  rules: {
    '@typescript-eslint/no-floating-promises': ['error', { ignoreVoid: false }],
    '@typescript-eslint/no-misused-promises': ['error', { checksVoidReturn: true }],
  }
  ```
  Await/return owned promises or handle rejection explicitly; bare `void op()` does not handle rejection, and do not disable JSX promise checks wholesale.
- <a id="react-r04"></a>**REACT-R04. Production build:** Produce a production build artifact.
- <a id="react-r05"></a>**REACT-R05. Logic & component tests:** Use Vitest for meaningful logic and component behaviour tests.
- <a id="react-r06"></a>**REACT-R06. UI behaviour tests:** Use Testing Library for meaningful component behaviour tests.

### Frontend tools *(new-repo opt-in)*
- <a id="react-r07"></a>**REACT-R07. Frontend composition:** Use React for application frontends.
- <a id="react-r08"></a>**REACT-R08. Dev server & build:** Default to Vite for client-rendered React apps with a separate FastAPI API when that setup fits (alternatives like Next.js apply when routing/SSR needs warrant them).

## Assessment checks
- When `deslop-please` is installed, run `deslop-please --lang python --json` or `deslop-please --lang typescript --json` (adding `--allow <path>` when the repository commits a baseline allowlist) for structural checks (`module-cycle`, `tangle`, `field-leak`, `shallow-module`, `wide-directory`, `long-file`) alongside Ruff/`mypy`/`tsc`/ESLint.
- Trace documented commands to effective paths, discovery, strictness, and loaded plugins (`pydantic.mypy`, `typescript-eslint` `projectService`)—a declared package or rule does not prove coverage or execution.
- A production build or passing Vitest count does not establish user behaviour or browser journeys ([SETUP-R09](setup.md#setup-r09)).
- Importing FastAPI/Pydantic/HTTPX does not establish validation, response meaning, or domain ownership; inspect real routes and error paths.
