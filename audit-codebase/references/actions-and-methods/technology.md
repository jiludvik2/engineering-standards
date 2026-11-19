# Technology methods

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

## Python methods

<a id="applying-development-defaults"></a>
<a id="py-m01"></a>
<a id="python-project-commands"></a>
### PY-M01. Python project commands

These are implementation choices and examples for the linked requirements, not additional defaults.

Use [PY-R05](../requirements/technology.md#py-r05) for strict mypy and [PY-R06](../requirements/technology.md#py-r06) for its Pydantic integration under their stated production conditions. PY-R06 applies when the Python code uses Pydantic.

For [PY-R01](../requirements/technology.md#py-r01), choose the uv operation for the task. Examples include `uv run`, `uv add`, `uv sync`, and `uvx`. These are alternatives, not a checklist.

<a id="py-m02"></a>
### PY-M02. Static checking configuration

The diagnostics below are prescribed by [PY-R04](../requirements/technology.md#py-r04) where that requirement applies. The TOML fragment shows how to add them to existing configuration without replacing other required checks:

```toml
[tool.ruff.lint]
extend-select = ["RUF006", "PLE1205", "PLE1206"]
```

`RUF006` detects discarded background-task handles. Retaining a handle does not prove supervision, cancellation handling, or completion. Use the existing task owner; this rule requires no new supervisor or queue. Ordinary unused-coroutine detection is already supplied by mypy under [PY-R05](../requirements/technology.md#py-r05).

`PLE1205` and `PLE1206` detect excess and missing arguments for supported logging format strings. They support [OPS-R01](../requirements/operations.md#ops-r01), but do not establish useful context or secret-free output. They do not prescribe blanket exception-handling bans.

Check effective rule selection, documented paths, and supported diagnostics under [VERIFY-R02](../requirements/verification.md#verify-r02). Retain narrow justified exceptions under [VERIFY-R03](../requirements/verification.md#verify-r03).


<a id="py-m03"></a>
### PY-M03. Python tool and checking assessment

For [PY-R02 through PY-R06](../requirements/technology.md#py-r02), trace the documented commands to their effective source selection and configuration. Distinguish Ruff checking from formatting changes. For pytest, inspect discovery and assertions against the intended behaviour. For mypy, inspect effective strictness and the selected paths. Where Pydantic is used, inspect whether the checker loads its prescribed plugin. A tool or plugin declaration alone does not establish any of these results.

Use [VERIFY-M02](verification.md#verify-m02) for scope and exceptions, and [PY-M02](#py-m02) for the specific Ruff diagnostics. Retained output establishes the result of the recorded command; static configuration inspection establishes no historical pass. Demonstrate changed safeguards under [VERIFY-A03](verification.md#verify-a03), including a valid control. Tests and type checks establish only the behaviours and distinctions they exercise.

For [PY-R07 through PY-R10](../requirements/technology.md#py-r07), follow the API path from serving and routing through request validation, response definitions, and outbound requests or API tests. Compare effective package use with each prescribed capability. Inspect how relevant invalid inputs and failures are handled under the accepted contracts. Importing the named packages does not establish correct validation, response meaning, or business-rule ownership. Read-only assessment can use source and retained evidence without starting a server or contacting a provider.

## React methods

<a id="react-m01"></a>
<a id="frontend-rendering"></a>
### REACT-M01. Frontend rendering

These are implementation choices and examples for the linked requirements, not additional defaults.

[REACT-R08](../requirements/technology.md#react-r08) makes Vite conditional on a client-rendered React application with a separate FastAPI API fitting the need. Next.js is one possible alternative for concrete rendering, routing, or server requirements. It is not mandatory or the only alternative.

Select evidence for the failure being prevented. These examples do not mandate a test distribution. Tool names are examples for existing repositories. Applicable new-repository requirements govern selected tools. Combine layers only when they detect distinct failures, and preserve required repository checks.

| Possible failure | Evidence to select |
|---|---|
| Incorrect React state or interaction | A component behaviour test with Testing Library and the existing runner. |

<a id="react-m02"></a>
### REACT-M02. Static checking configuration

Strict checking is prescribed by [REACT-R02](../requirements/technology.md#react-r02) where that requirement applies. Merge this setting into the existing project configuration:

```json
{
	"compilerOptions": {
		"strict": true
	}
}
```

Run the separate compiler check with `tsc --noEmit --project tsconfig.json`. Inspect effective options and file selection; `strict: true` can be weakened by individual overrides. Justify exceptions under [VERIFY-R03](../requirements/verification.md#verify-r03). Strict checking does not eliminate explicit `any`, validate external input, or prevent every type assertion.

The package, type information, and promise-rule settings below are prescribed by [REACT-R03](../requirements/technology.md#react-r03) where that requirement applies. Declare `typescript-eslint` as a development dependency alongside compatible TypeScript and ESLint versions. The flat-configuration arrangement and `src` glob illustrate integration choices. Merge the required settings into the existing configuration while retaining every adopted checking path and other required rules.

```js
import tseslint from 'typescript-eslint';

export default [
	{
		files: ['src/**/*.{ts,tsx}'],
		languageOptions: {
			parser: tseslint.parser,
			parserOptions: {
				projectService: true,
				tsconfigRootDir: import.meta.dirname,
			},
		},
		plugins: { '@typescript-eslint': tseslint.plugin },
		rules: {
			'@typescript-eslint/no-floating-promises': ['error', { ignoreVoid: false }],
			'@typescript-eslint/no-misused-promises': ['error', { checksVoidReturn: true }],
		},
	},
];
```

Verify that each selected file receives type information from its intended project. A configured rule does not establish effective coverage under [VERIFY-R02](../requirements/verification.md#verify-r02).

Await or return a promise when the operation owns or delegates its outcome. Handle rejection in a callback wrapper, or use an existing supervised background operation where its contract permits it. Bare `void operation()` does not handle rejection. Do not disable promise-returning callback checks wholesale for JSX; retain narrow justified exceptions under VERIFY-R03.

These checks support [operation ownership, DOMAIN-R01](../requirements/domain.md#domain-r01), [communication semantics, COMM-R02](../requirements/communication.md#comm-r02), and [diagnostics, OPS-R01](../requirements/operations.md#ops-r01). They do not prove successful completion, correct cancellation, or that a background supervisor observes failures. Reuse the existing compiler and lint configuration rather than enabling an unrelated all-rules preset.

<a id="react-m03"></a>
### REACT-M03. Frontend source, build, and test assessment

For [REACT-R01](../requirements/technology.md#react-r01), inspect the maintained React source and its TypeScript compilation scope. For [REACT-R04](../requirements/technology.md#react-r04), identify the production-build command and output. Retained successful build output establishes artifact generation on that revision; source and configuration alone do not. A build does not establish correct user behaviour.

For [REACT-R05](../requirements/technology.md#react-r05) and [REACT-R06](../requirements/technology.md#react-r06), inspect Vitest discovery and Testing Library use, then compare assertions with intended logic or component interactions. Package names and test counts do not establish meaningful protection. Use [VERIFY-M01](verification.md#verify-m01) for expected-result credibility. Browser journeys remain a separate claim under [SETUP-M04](setup.md#setup-m04).

For [REACT-R07](../requirements/technology.md#react-r07) and [REACT-R08](../requirements/technology.md#react-r08), follow the actual frontend composition and build paths, not only dependencies. Assess Vite within the rendering and API conditions explained by [REACT-M01](#react-m01). Configuration establishes the selected tool; retained or permitted execution establishes its observed output. These methods do not select a framework for an existing repository or impose a new build, test, or browser command.
