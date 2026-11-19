# Technology requirements

Select applicable groups through the [standards selector](../select-relevant-standards.md). Apply its [applicability and reference types](../select-relevant-standards.md#applicability). Section conditions remain part of each requirement when cited alone.

## Python

<a id="start-a-new-repository"></a>
### Python runtime and development tools

The selected baseline applies to new repositories, including spikes, where each adopted requirement's language or purpose applies.

<a id="dd-003"></a>
<a id="py-r01"></a>
#### PY-R01. Program execution and dependency management

Use Python as the runtime and uv for dependency and environment management in Python projects.

Enforcement and verification: [Python commands, PY-M01](../actions-and-methods/technology.md#py-m01), [Effective tool use, SETUP-M03](../actions-and-methods/setup.md#setup-m03).

<a id="dd-007"></a>
<a id="py-r02"></a>
#### PY-R02. Source linting and formatting

Use Ruff to lint and format Python code.

Enforcement and verification: [Python tool and checking assessment, PY-M03](../actions-and-methods/technology.md#py-m03).


<a id="python-production-checking"></a>
### Production checking

Selected production requirements apply to production code in new repositories and before a new spike repository is promoted to production, under the accepted transition. Each requirement retains its language and interface conditions.

For production code in any language, apply [VERIFY-R07](verification.md#verify-r07) for the same pinned local and CI checks and documented commands.

<a id="dd-011"></a>
<a id="python-checks"></a>
<a id="py-r03"></a>
#### PY-R03. Automated behaviour testing

Run pytest over documented Python paths.

Enforcement and verification: [Python tool and checking assessment, PY-M03](../actions-and-methods/technology.md#py-m03), [Test credibility, VERIFY-M01](../actions-and-methods/verification.md#verify-m01).

<a id="dd-012"></a>
<a id="py-r04"></a>
#### PY-R04. Source lint and format verification

Run Ruff lint and format checks over documented Python paths. Enable `RUF006`, `PLE1205`, and `PLE1206`.

Enforcement and verification: [Ruff configuration, PY-M02](../actions-and-methods/technology.md#py-m02), [Effective checking, PY-M03](../actions-and-methods/technology.md#py-m03).

<a id="dd-013"></a>
<a id="py-r05"></a>
#### PY-R05. Static type checking

Run mypy in strict mode over documented Python paths.

Enforcement and verification: [Type-checker and plugin assessment, PY-M03](../actions-and-methods/technology.md#py-m03), [Effective configuration, VERIFY-M02](../actions-and-methods/verification.md#verify-m02).

<a id="dd-014"></a>
<a id="py-r06"></a>
#### PY-R06. Model-aware static type checking

When Python code uses Pydantic, enable `pydantic.mypy`. Do not add Pydantic solely to enable its plugin.

Enforcement and verification: [Type-checker and plugin assessment, PY-M03](../actions-and-methods/technology.md#py-m03), [Effective configuration, VERIFY-M02](../actions-and-methods/verification.md#verify-m02).

For production Python checking, apply [VERIFY-R03](verification.md#verify-r03) for narrow justified exceptions and [VERIFY-R02](verification.md#verify-r02) for explicit scope and exclusions.


<a id="python-web-api-tools"></a>
### Python web APIs

Apply these choices to code, dependencies, and tooling introduced into new repositories, only where their language and purpose apply. They do not select the agent's own research or browsing tools. Runtime instructions and source permissions govern those activities.

<a id="dd-028"></a>
<a id="python-web-apis"></a>
<a id="py-r07"></a>
#### PY-R07. HTTP API implementation

Use FastAPI to implement Python web APIs.

Enforcement and verification: [API tool and contract assessment, PY-M03](../actions-and-methods/technology.md#py-m03).

<a id="dd-029"></a>
<a id="py-r08"></a>
#### PY-R08. HTTP application serving

Serve Python web APIs with Uvicorn.

Enforcement and verification: [API tool and contract assessment, PY-M03](../actions-and-methods/technology.md#py-m03).

<a id="dd-030"></a>
<a id="py-r09"></a>
#### PY-R09. Data validation and response contracts

Use Pydantic to validate incoming data and define responses for Python web APIs.

Enforcement and verification: [API tool and contract assessment, PY-M03](../actions-and-methods/technology.md#py-m03).

<a id="dd-031"></a>
<a id="py-r10"></a>
#### PY-R10. HTTP service invocation and API testing

Use HTTPX for outbound HTTP requests and compatible API tests in Python web APIs.

Enforcement and verification: [API tool and contract assessment, PY-M03](../actions-and-methods/technology.md#py-m03).

For Python web APIs, apply [DOMAIN-R01](domain.md#domain-r01) for business-rule ownership.

## JavaScript

### JavaScript tools

Apply these choices to code, dependencies, and tooling introduced into new repositories, only where their language and purpose apply. They do not select the agent's own research or browsing tools. Runtime instructions and source permissions govern those activities.

<a id="dd-034"></a>
<a id="select-tools-for-a-new-repository"></a>
<a id="js-r01"></a>
#### JS-R01. Tool execution

Use Node.js to execute JavaScript tooling.

Enforcement and verification: [Effective runtime and package-manager use, SETUP-M03](../actions-and-methods/setup.md#setup-m03).

<a id="dd-035"></a>
<a id="js-r02"></a>
#### JS-R02. Dependency management

Use npm to manage packages for JavaScript tooling.

Enforcement and verification: [Effective runtime and package-manager use, SETUP-M03](../actions-and-methods/setup.md#setup-m03).

## React

<a id="react-production-checking"></a>
### Production React checking

Selected production requirements apply to production code in new repositories and before a new spike repository is promoted to production, under the accepted transition. Each requirement retains its language and interface conditions.

For production code in any language, apply [VERIFY-R07](verification.md#verify-r07) for the same pinned local and CI checks and documented commands.

<a id="dd-016"></a>
<a id="react-checks"></a>
<a id="react-r01"></a>
#### REACT-R01. Static type contracts

Write React code in TypeScript.

Enforcement and verification: [Frontend source, build and test assessment, REACT-M03](../actions-and-methods/technology.md#react-m03).

<a id="dd-017"></a>
<a id="react-r02"></a>
#### REACT-R02. Independent static type verification

Check React code over documented paths through a separate TypeScript compiler invocation with `strict: true`.

Enforcement and verification: [Static checking configuration, REACT-M02](../actions-and-methods/technology.md#react-m02).

<a id="dd-018"></a>
<a id="react-r03"></a>
#### REACT-R03. Static code-quality checking

Use ESLint with `typescript-eslint` and type information over documented React code paths. Enable `@typescript-eslint/no-floating-promises` as an error with `ignoreVoid: false`, and `@typescript-eslint/no-misused-promises` as an error with `checksVoidReturn: true`.

Enforcement and verification: [Static checking configuration, REACT-M02](../actions-and-methods/technology.md#react-m02).

For production React checking, apply [VERIFY-R02](verification.md#verify-r02) for effective configuration and scope and [VERIFY-R03](verification.md#verify-r03) for narrow justified exceptions.

<a id="dd-019"></a>
<a id="react-r04"></a>
#### REACT-R04. Production artifact generation

Produce a production build of React code.

Enforcement and verification: [Frontend source, build and test assessment, REACT-M03](../actions-and-methods/technology.md#react-m03).

<a id="dd-020"></a>
<a id="react-r05"></a>
#### REACT-R05. Logic and component behaviour testing

Use Vitest for meaningful logic and component behaviour tests of React code.

Enforcement and verification: [Frontend source, build and test assessment, REACT-M03](../actions-and-methods/technology.md#react-m03).

<a id="dd-021"></a>
<a id="react-r06"></a>
#### REACT-R06. User-interface behaviour testing

Use Testing Library for meaningful React component behaviour tests.

Enforcement and verification: [Frontend source, build and test assessment, REACT-M03](../actions-and-methods/technology.md#react-m03).


### React tools

Apply these choices to code, dependencies, and tooling introduced into new repositories, only where their language and purpose apply. They do not select the agent's own research or browsing tools. Runtime instructions and source permissions govern those activities.

<a id="dd-033"></a>
<a id="frontends-and-javascript-tooling"></a>
<a id="react-r07"></a>
#### REACT-R07. Interface composition and rendering

Use React for application frontends.

Enforcement and verification: [Frontend rendering, REACT-M01](../actions-and-methods/technology.md#react-m01), [Effective frontend tool use, REACT-M03](../actions-and-methods/technology.md#react-m03).

<a id="dd-036"></a>
<a id="react-r08"></a>
#### REACT-R08. Development serving and production artifact generation

Vite is the default for a client-rendered React application with a separate FastAPI API when that setup fits.

Enforcement and verification: [Frontend rendering, REACT-M01](../actions-and-methods/technology.md#react-m01), [Effective frontend tool use, REACT-M03](../actions-and-methods/technology.md#react-m03).
