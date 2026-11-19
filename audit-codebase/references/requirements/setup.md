# Repository setup and dependency safeguards requirements

Select applicable groups through the [standards selector](../select-relevant-standards.md). Apply its [applicability and reference types](../select-relevant-standards.md#applicability). Section conditions remain part of each requirement when cited alone.

<a id="start-a-new-repository"></a>
## Repository baseline

The selected baseline applies to new repositories, including spikes, where each adopted requirement's language or purpose applies.

<a id="dd-004"></a>
<a id="setup-r01"></a>
### SETUP-R01. Declared runtime and development dependencies

Project dependencies are declared, including development tools and plugins needed by the documented checks and run commands.

Enforcement and verification: [Declarations and lock enforcement, SETUP-M01](../actions-and-methods/setup.md#setup-m01).

<a id="dd-005"></a>
<a id="setup-r02"></a>
### SETUP-R02. Committed applicable lockfiles

Applicable lockfiles are committed.

Enforcement and verification: [Declarations and lock enforcement, SETUP-M01](../actions-and-methods/setup.md#setup-m01).

<a id="dd-006"></a>
<a id="setup-r03"></a>
### SETUP-R03. Documented reproducible run command

A reproducible run command is documented.

Enforcement and verification: [Run-command and selected-tool assessment, SETUP-M03](../actions-and-methods/setup.md#setup-m03).

<a id="dd-009"></a>
<a id="setup-r04"></a>
### SETUP-R04. Source-control credential exclusion and proportionate detection

Secrets remain outside source control. Where relevant credential exposure and missing detection coverage warrant a safeguard, an established secret scanner covers the applicable source-control paths and recognizable credential classes. Scope and configuration are proportionate to the exposure and repository purpose. A credential-free bounded spike does not require a scanning platform.

Enforcement and verification: [Credential safeguards, SETUP-M02](../actions-and-methods/setup.md#setup-m02).

<a id="dd-010"></a>
<a id="setup-r08"></a>
### SETUP-R08. Focused check supporting the new repository's claim

A focused check demonstrates the claimed result.

Enforcement and verification: [Evidence for the claimed result, VERIFY-M05](../actions-and-methods/verification.md#verify-m05).

Required actions, when triggered: [Verify a bounded spike claim, SETUP-A03](../actions-and-methods/setup.md#setup-a03), [Report results and limits, VERIFY-A11](../actions-and-methods/verification.md#verify-a11).

Procedures: [Report results and limits, VERIFY-A11](../actions-and-methods/verification.md#verify-a11) and,
for bounded spikes, [verify the spike claim, SETUP-A03](../actions-and-methods/setup.md#setup-a03).


<a id="prepare-production-code-in-a-new-repository"></a>
## Production safeguards

Selected production requirements apply to production code in new repositories and before a new spike repository is promoted to production, under the accepted transition. Each requirement retains its language and interface conditions.

For production code in any language, apply [VERIFY-R07](verification.md#verify-r07) for the same pinned local and CI checks and documented commands.

<a id="dd-023"></a>
<a id="setup-r05"></a>
### SETUP-R05. Enforced manifest-lockfile consistency

Production code enforces applicable lockfiles through documented install or run configuration that rejects manifest-lockfile inconsistency rather than silently resolving it.

Enforcement and verification: [Declarations and lock enforcement, SETUP-M01](../actions-and-methods/setup.md#setup-m01).

<a id="dd-026"></a>
<a id="setup-r09"></a>
### SETUP-R09. Critical browser-journey verification

Applications with a browser interface have a small Playwright suite for critical user journeys.

Enforcement and verification: [Browser verification, SETUP-M04](../actions-and-methods/setup.md#setup-m04).

Required actions, when triggered: [Verify production failure cases and interfaces, SETUP-A04](../actions-and-methods/setup.md#setup-a04).

The [Playwright tool choice, SETUP-R06](#setup-r06), also applies to browser interaction and end-to-end verification in a new repository. Its scope is broader than this production-suite requirement.


<a id="select-tools-for-a-new-repository"></a>
## Browser and website tools

Apply these choices to code, dependencies, and tooling introduced into new repositories, only where their language and purpose apply. They do not select the agent's own research or browsing tools. Runtime instructions and source permissions govern those activities.

<a id="dd-037"></a>
<a id="setup-r06"></a>
### SETUP-R06. Browser interaction automation and end-to-end verification

Use Playwright for browser interaction and end-to-end verification.

Enforcement and verification: [Browser verification, SETUP-M04](../actions-and-methods/setup.md#setup-m04).

<a id="dd-038"></a>
<a id="setup-r07"></a>
### SETUP-R07. Website content acquisition with anti-bot resilience

Use Scrapling for website content collection and extraction.

Enforcement and verification: [Run-command and selected-tool assessment, SETUP-M03](../actions-and-methods/setup.md#setup-m03).

Procedure: [Choose proportionate and permitted retrieval, SETUP-A05](../actions-and-methods/setup.md#setup-a05),
within the applicable tool requirements and acquisition limits.
