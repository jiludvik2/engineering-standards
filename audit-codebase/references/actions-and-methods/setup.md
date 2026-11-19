# Repository setup and dependency safeguards actions and methods

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

Selected requirements retain their language, purpose, spike, and production conditions. Creating a repository alone does not adopt the defaults. Existing repositories preserve established tools unless adoption is requested.

Keep source collection through Scrapling distinct from application verification.

## Repository setup and dependency safeguards actions

### Create or promote a repository

<a id="wp-016"></a>
<a id="create-or-promote-a-repository"></a>
<a id="setup-a01"></a>
#### SETUP-A01. Establish the selected repository baseline

During new-repository setup, including a spike, read the [development defaults](../select-relevant-standards.md#development-default-conditions) selected by accepted setup requirements or user instructions. Establish the accepted requirements, source revision, scope, exceptions, and any agreed transition in repository `AGENTS.md`, directly or by reference to accepted policy. Apply the selected baseline within its language and purpose conditions. Routine choices within accepted setup need no additional approval round. Repository creation alone does not adopt the defaults.

<a id="wp-017"></a>
<a id="setup-a02"></a>
#### SETUP-A02. Meet adopted production requirements before promotion

Before promoting a new spike repository to production, meet the adopted [production requirements](../select-relevant-standards.md#development-default-conditions) under the accepted transition. Report unmet obligations rather than waiving them for the promotion. A change to adoption needs authorisation. This promotion rule does not adopt additional requirements or authorise adoption in other existing repositories.

<a id="wp-008"></a>
<a id="setup-a03"></a>
#### SETUP-A03. Verify a bounded spike claim

For a bounded spike in a new repository, select checks that support its claim and state the experiment's limits. This supplies the bounded-spike procedure for [SETUP-R08](../requirements/setup.md#setup-r08).

<a id="wp-018"></a>
<a id="setup-a04"></a>
#### SETUP-A04. Verify production failure cases and interfaces

For production code in a new repository, and before promoting a new spike repository, verify important failure cases and relevant API, persistence, and browser behaviour. Apply [DATA-A01](data.md#data-a01) to persistence and [VERIFY-A11](verification.md#verify-a11) to evidence and limits. The required critical browser suite is defined by [SETUP-R09](../requirements/setup.md#setup-r09) within its adopted scope.

<a id="wp-019"></a>
<a id="setup-a05"></a>
#### SETUP-A05. Choose proportionate and permitted retrieval

When selecting retrieval tooling for a new repository, choose the least complex permitted method that meets its applicable tool requirements. Follow runtime browser rules, source permissions, and the calling skill's acquisition limits. Project defaults do not select the agent's research tools.

<a id="wp-020"></a>
<a id="setup-a06"></a>
#### SETUP-A06. Add infrastructure and specialist tools for a demonstrated need

For a new repository, add supporting infrastructure only when needed. In that repository, add specialist checking or generation tools only for demonstrated gaps. Reuse existing infrastructure before adding a tool or abstraction. The [listed examples](#optional-infrastructure-examples) are not required installations.


## Methods

<a id="setup-m01"></a>
<a id="enforcing-lockfiles"></a>
### SETUP-M01. Enforcing lockfiles

For applicable [SETUP-R01](../requirements/setup.md#setup-r01) and [SETUP-R02](../requirements/setup.md#setup-r02), compare dependencies required by documented commands with declarations, including checker plugins and development tools. Confirm that applicable lockfiles are tracked by Git. A file on disk alone does not establish that it is committed.

For [SETUP-R05](../requirements/setup.md#setup-r05), `uv run --locked` and `npm ci` are example mechanisms. Inspect the documented install or run command and its configuration for lock enforcement. An equivalent workflow may enforce lockfile consistency with different commands. A lockfile's presence alone does not establish manifest consistency.

Declarations, Git state, and command configuration support static conclusions. Resolver validation or installation results require retained execution evidence. Do not infer a successful install or historical use from a configured command.

<a id="setup-m02"></a>
<a id="credential-detection"></a>
### SETUP-M02. Credential detection

For applicable [SETUP-R04](../requirements/setup.md#setup-r04), identify relevant credential classes and source-control exposure before selecting detection. Reuse established scanning tools and existing coverage. Where exposure and missing coverage warrant adoption, scope scanning to the relevant paths and recognizable credential classes. Keep exceptions narrow under [VERIFY-R03](../requirements/verification.md#verify-r03). Existing-repository adoption still requires the user's specific request.

For a new or materially changed scanner safeguard, apply [VERIFY-A03](verification.md#verify-a03) with harmless synthetic credentials recognized by the selected scanner and a valid non-secret control. Never introduce real credentials for a demonstration. Detection establishes coverage of the exercised patterns and paths, not the absence of all secrets. Source scanning does not establish that runtime logs keep sensitive values private. Assess runtime outputs through [failure diagnostics](operations.md#ops-m02) when relevant.

<a id="setup-m03"></a>
### SETUP-M03. Run-command and selected-tool assessment

For [SETUP-R03](../requirements/setup.md#setup-r03), trace the documented run command from its stated working directory through declared dependencies, configuration, and supported entry point. A permitted run or retained result can establish that it starts the intended application. A command's presence alone does not establish reproducibility.

For selected runtime, package-manager, framework, and acquisition-tool requirements, compare the adopted choice with declarations, configuration, and actual call sites or command paths. Follow the capability the package is required to provide. A dependency entry alone does not establish that the application uses it for that capability. For [SETUP-R07](../requirements/setup.md#setup-r07), inspect the content-collection path rather than unrelated browser verification. Apply [SETUP-A05](#setup-a05) when its retrieval-selection trigger applies.

Retained output or permitted execution can resolve uncertainty about effective use. Do not infer historical execution from source or require a fresh installation, external request, or tool migration merely to assess the choice. Conditions and mandatory choices remain in the owning requirement; this method does not offer substitutions.

<a id="setup-m04"></a>
### SETUP-M04. Browser verification

For [SETUP-R06](../requirements/setup.md#setup-r06), inspect whether the selected browser-automation path uses Playwright. For [SETUP-R09](../requirements/setup.md#setup-r09), also identify the critical user journeys the suite exercises and compare assertions with their intended results. Apply the requirement's production and browser-interface conditions regardless of frontend language or framework.

Inspect source, discovery configuration, and retained output for the supported browser path. Where execution is required and permitted, exercise the relevant journey with isolated data and inspect the resulting interface or state. A declared package, empty suite, or passing mocked component test does not establish an exercised browser journey. A successful selected journey does not establish all browser behaviour. These methods do not expand the required suite or authorise external side effects.

## Optional infrastructure examples

Procedure: [Add infrastructure and specialist tools for a demonstrated need, SETUP-A06](#setup-a06),
when selecting additional tools for a new repository.

Supporting infrastructure includes Docker, ORMs, queues, UI libraries, packaging backends and specialist data libraries. Specialist checking or generation tools include contract generators, import checks and property-based testing. These are examples, not required installations.
