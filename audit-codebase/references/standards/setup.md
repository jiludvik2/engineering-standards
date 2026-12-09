# Repository setup and dependency safeguards

Opt-in repository defaults organized into named [adoption profiles](../profiles.md) (`Lightweight` and `Production`); apply only when explicitly adopted or instructed per [governance](../governance.md). Uncommitted spikes live outside standards (for example, in gitignored `.scratch/`).

## Requirements

### Lightweight profile baseline

<a id="setup-r01"></a>
#### SETUP-R01. Declared runtime and development dependencies
Declare project dependencies and minimum runtime versions, including development tools and plugins required by documented checks and run commands (zero-dependency standard-library Python components satisfy this by documenting their minimum Python version).

<a id="setup-r02"></a>
#### SETUP-R02. Committed applicable lockfiles
Commit applicable lockfiles to Git whenever package-manager dependencies exist (zero-dependency standard-library components without manifests need no lockfile).

<a id="setup-r03"></a>
#### SETUP-R03. Documented reproducible run command
Document a reproducible run command with working directory and prerequisites.

<a id="setup-r04"></a>
#### SETUP-R04. Source-control credential exclusion and mandatory secret scanning
Keep secrets and hardcoded local user-home paths out of source control.
Every adoption profile requires automated secret scanning with the
[standard Betterleaks baseline](../secret-scanning.md). Keep its minimum version (`>= 1.10.1`
`< 2.0.0` locally) and safe runtime defaults, enforce exact pinned versions in CI via
`BETTERLEAKS_REQUIRED_VERSION` and checksum verification, and review and record any repository-specific
exceptions. Where CI exists, make the scan a blocking check on incoming changes. Otherwise, require
a documented blocking scan before delivery. Missing scanner tooling or execution errors leave this
requirement unmet.

Scan existing tracked content and Git history at initial adoption. Subsequent scans cover incoming
commits, including credentials added and removed within the same change. Use narrowly scoped,
reviewed exceptions for confirmed false positives; do not blanket-exclude documentation or tests.
This requirement does not require introducing CI into a repository that has none.

<a id="setup-r05"></a>
#### SETUP-R05. Enforced manifest-lockfile consistency
When manifests and lockfiles exist, enforce lockfiles through documented install/run configuration that rejects manifest-lockfile inconsistency (for example `uv run --locked`, `npm ci`) rather than silently re-resolving (zero-dependency standard-library Python components satisfy this without `pyproject.toml` or `uv.lock`).

<a id="setup-r08"></a>
#### SETUP-R08. Focused check supporting the new repository's claim
Include a focused check demonstrating the claimed result and state scope limits.

<a id="setup-r13"></a>
#### SETUP-R13. Repository code, ephemeral, and durable data boundaries
Keep tracked source code and static assets, gitignored ephemeral work (`.scratch/`, `.audit/`, tool caches), and durable runtime data cleanly separated. Store durable runtime data either in anchored gitignored directories (e.g., `/data/`, `/artifacts/`) or outside the checkout under platform-standard user/app-data roots (`$XDG_CONFIG_HOME`, `$XDG_DATA_HOME`, `$XDG_STATE_HOME`, `$XDG_CACHE_HOME`, or OS equivalents resolved with environment overrides so tests isolate cleanly and checkouts remain disposable). Do not commit runtime data, caches, or scratch files to Git, and keep no tracked files matching `.gitignore`.

### Production profile safeguards

Also apply [VERIFY-R07](verification.md#verify-r07) for consistent pinned local and CI checks.

<a id="setup-r09"></a>
#### SETUP-R09. Critical browser-journey verification
Production applications with a browser interface maintain a small Playwright suite exercising critical user journeys.

<a id="setup-r10"></a>
#### SETUP-R10. Architectural linting (`deslop-please`)
Production repositories with Rust, TypeScript/JavaScript, Go, or Python code run pinned `deslop-please` in Pre-PR/CI ([VERIFY-R07, R08](verification.md#verify-r07)). Enforce coupling diagnostics (`module-cycle`, `tangle`, `field-leak`) strictly; treat size/shape heuristics (`long-file`, `wide-directory`, `shallow-module`) as cohesion signals to resolve from first principles or explicitly baseline via a reviewed `--allow <path>` entry when a cohesive module legitimately exceeds the heuristic ([VERIFY-R03](verification.md#verify-r03), [VERIFY-A07](verification.md#verify-a07), keeping `--update-allow` out of check commands per [VERIFY-R06](verification.md#verify-r06)). For multi-configuration Rust builds, run once per required target or feature configuration.

<a id="setup-r12"></a>
#### SETUP-R12. Dependency vulnerability auditing
Production repositories run an established pinned dependency vulnerability scanner in CI (e.g., `pip-audit`, `npm audit --audit-level=high`, `cargo audit`, `govulncheck`) alongside lockfile enforcement (`SETUP-R05`), using narrow reviewed exceptions only for unfixable advisories ([VERIFY-R03](verification.md#verify-r03)).

<a id="default-browser-retrieval-tools"></a>
### Default browser & retrieval tools *(mandatory in `Lightweight` and `Production` profiles when applicable)*
When browser interaction, browser UI verification, or website content scraping applies, default to **Playwright** for browser interaction and end-to-end verification (`SETUP-R09` under `Production`), and **Scrapling** for website content collection with anti-bot resilience (`SETUP-A05`), distinct from an agent's own research tools.

## Triggered actions

<a id="setup-a02"></a>
### SETUP-A02. Meet adopted production requirements before promotion
Before promoting a `Lightweight` repository or component to the `Production` profile, meet adopted `Production` requirements—including failure cases, API/persistence ([DATA-A01](data.md#data-a01)), and browser (`SETUP-R09`) verification—and report unmet obligations rather than waiving them.

<a id="setup-a05"></a>
### SETUP-A05. Choose proportionate and permitted retrieval
Choose the least complex permitted retrieval method meeting adopted tool requirements, honouring source permissions and calling-skill acquisition limits.

<a id="setup-a06"></a>
### SETUP-A06. Add infrastructure and specialist tools only for demonstrated need
Reuse existing infrastructure before adding Docker, ORMs, queues, UI libraries, contract generators, bespoke custom import-check scripts, or property-based testing. Where structural linting is needed on Rust, TypeScript/JavaScript, Go, or Python codebases, prefer `deslop-please` over custom one-off module/import checkers.

## Key mechanisms and assessment checks

- **Standard checkers (`SETUP-R10`, `R12`):** See [automated checkers](../select-relevant-standards.md#automated-checkers) for `deslop-please` commands. Verify pinned execution in CI (not merely prose mentions); confirm `deslop-please` `--allow` additions are reviewed under [VERIFY-A07](verification.md#verify-a07) (note `deslop-please 0.2.0` has no per-lint severity flag, so CI either filters `--json` by lint or runs with `--allow <path>`).
- **Lockfiles (`SETUP-R01`, `R02`, `R05`):** Verify lockfiles are Git-tracked (not just on disk) and compare declared deps/plugins with documented commands. Presence of a lockfile alone does not prove lock enforcement or a working install.
- **Secret scanning (`SETUP-R04`):** Demonstrate new/changed scanners with harmless *synthetic* credentials + a valid non-secret control ([VERIFY-A03](verification.md#verify-a03))—never use real credentials. Source scanning does not check runtime logs ([OPS-R01](operations.md#ops-r01)).
- **Browser & retrieval checks (`SETUP-R03`, `R09`):** Verify actual call sites and command paths, not just manifest entries. A declared Playwright package, empty suite, or mocked component test does not prove an exercised browser journey.
- **File boundaries (`SETUP-R13`):** Run `git ls-files -ci --exclude-standard` to catch tracked files matching `.gitignore`; check that `.scratch/`, `.audit/`, tool caches, and runtime data directories are ignored without accidentally hiding tracked source or project directories (anchor repo-root data dirs such as `/data/` when packaged static assets live under `src/`). Verify runtime code never writes mutable user data back into source or installed package directories.
