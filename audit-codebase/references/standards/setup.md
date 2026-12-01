# Repository setup and dependency safeguards

New-repository and stack defaults apply **only** when explicitly adopted or instructed, retaining their language, purpose, spike, and production conditions; see [governance](../governance.md).

## Requirements

### Repository baseline *(new repos, incl. spikes)*

<a id="setup-r01"></a>
#### SETUP-R01. Declared runtime and development dependencies
Declare project dependencies, including development tools and plugins required by documented checks and run commands.

<a id="setup-r02"></a>
#### SETUP-R02. Committed applicable lockfiles
Commit applicable lockfiles to Git.

<a id="setup-r03"></a>
#### SETUP-R03. Documented reproducible run command
Document a reproducible run command with working directory and prerequisites.

<a id="setup-r04"></a>
#### SETUP-R04. Source-control credential exclusion and proportionate detection
Keep secrets out of source control. Where exposure and missing coverage warrant it, configure an established secret scanner over applicable paths and recognizable credential classes (a credential-free bounded spike needs no scanning platform).

<a id="setup-r08"></a>
#### SETUP-R08. Focused check supporting the new repository's claim
Include a focused check demonstrating the claimed result (see [SETUP-A03](#setup-a03) and [VERIFY-A11](verification.md#verify-a11)).

### Production safeguards *(new-repo production / spike promotion)*

Also apply [VERIFY-R07](verification.md#verify-r07) for consistent pinned local and CI checks.

<a id="setup-r05"></a>
#### SETUP-R05. Enforced manifest-lockfile consistency
Production code enforces lockfiles through documented install/run configuration that rejects manifest-lockfile inconsistency (e.g., `uv run --locked`, `npm ci`) rather than silently re-resolving.

<a id="setup-r09"></a>
#### SETUP-R09. Critical browser-journey verification
Production applications with a browser interface maintain a small Playwright suite exercising critical user journeys (see [SETUP-A04](#setup-a04)).

### Browser and website tools *(new-repo opt-in, not agent's own research tools)*

<a id="setup-r06"></a>
#### SETUP-R06. Browser interaction automation and end-to-end verification
Use Playwright for browser interaction and end-to-end verification.

<a id="setup-r07"></a>
#### SETUP-R07. Website content acquisition with anti-bot resilience
Use Scrapling for website content collection and extraction (separate from browser verification; follow [SETUP-A05](#setup-a05)).

## Triggered actions

<a id="setup-a01"></a>
### SETUP-A01. Establish the selected repository baseline
During new-repository setup, record accepted requirements, source revision, scope, exceptions, and transitions in `AGENTS.md` (or referenced policy) and apply them within their conditions.

<a id="setup-a02"></a>
### SETUP-A02. Meet adopted production requirements before promotion
Before promoting a new spike repository to production, meet adopted production requirements under the agreed transition—report unmet obligations rather than waiving them.

<a id="setup-a03"></a>
### SETUP-A03. Verify a bounded spike claim
Select focused checks supporting the spike's claim and state experiment limits.

<a id="setup-a04"></a>
### SETUP-A04. Verify production failure cases and interfaces
For new-repo production code or spike promotion, verify important failure cases and relevant API, persistence ([DATA-A01](data.md#data-a01)), and browser (`SETUP-R09`) behaviour, reporting limits via [VERIFY-A11](verification.md#verify-a11).

<a id="setup-a05"></a>
### SETUP-A05. Choose proportionate and permitted retrieval
Choose the least complex permitted retrieval method meeting adopted tool requirements, honouring source permissions and calling-skill acquisition limits.

<a id="setup-a06"></a>
### SETUP-A06. Add infrastructure and specialist tools only for demonstrated need
Reuse existing infrastructure before adding Docker, ORMs, queues, UI libraries, contract generators, import checks, or property-based testing.

## Key mechanisms and assessment checks

- **Lockfiles (`SETUP-R01`, `R02`, `R05`):** Verify lockfiles are Git-tracked (not just on disk) and compare declared deps/plugins with documented commands. Presence of a lockfile alone does not prove lock enforcement or a working install.
- **Secret scanning (`SETUP-R04`):** Demonstrate new/changed scanners with harmless *synthetic* credentials + a valid non-secret control ([VERIFY-A03](verification.md#verify-a03))—never use real credentials. Source scanning does not check runtime logs ([OPS-R01](operations.md#ops-r01)).
- **Selected tools & browser checks (`SETUP-R03`, `R06`, `R07`, `R09`):** Verify actual call sites and command paths, not just manifest entries. A declared Playwright package, empty suite, or mocked component test does not prove an exercised browser journey.
