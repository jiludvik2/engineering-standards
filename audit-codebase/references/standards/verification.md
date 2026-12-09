# Verification standards

Shared properties of checks, gates, and verification facilities across all areas; see [governance](../governance.md).

## Requirements

### Check scope and credibility
- <a id="verify-r01"></a>**VERIFY-R01. Traceable protection:** Code, config, or guidance identifies how each important rule is protected, where enforcement lives, which check exercises it, and what still needs judgment (no separate registry required).
- <a id="verify-r02"></a>**VERIFY-R02. Explicit checking scope:** Each check's selected paths, discovery rules, exclusions, overrides, loaded plugins, and limits are identifiable and deliver adopted checking strength.
- <a id="verify-r03"></a>**VERIFY-R03. Justified exceptions:** Suppressions, exclusions, and disabled diagnostics are narrow, justified, and reviewable; avoid bare suppressions (`# type: ignore`, `# noqa`, `@ts-ignore`, `@ts-nocheck`, bare `eslint-disable`), name specific diagnostics, and enable unused-suppression checks where supported. Committed per-diagnostic baseline allowlists (such as `deslop-please --allow <path>` listing exact `<lint> <key>` entries) satisfy narrow legacy suppression while failing on new violations even when fixing an entry does not fail CI (`fixed_allowed` stays inspectable via `--json`).
- <a id="verify-r04"></a>**VERIFY-R04. Checks suited to claims:** Checks establish the properties they claim (static checks do not prove runtime, integration, or persistence guarantees).
- <a id="verify-r05"></a>**VERIFY-R05. Independent expected results:** Expected outcomes come from accepted requirements, known examples, or independent contracts—not derived solely from the implementation under test.
- <a id="verify-r18"></a>**VERIFY-R18. Credible stochastic and model-backed evaluation:** Keep deterministic contract and schema checks separate from stochastic quality thresholds. Score against a frozen, versioned benchmark or gold set isolated from prompts, few-shot examples, and tuning inputs to prevent target leakage, and validate model outputs fail-closed against an explicit schema or parser at the boundary. Report raw case counts (passed, failed, expected gold-set abstentions versus pipeline failures on decidable cases, and errors) rather than aggregate averages alone. Enforce explicit call, token or spend, and wall-time ceilings on metered runs.

### Check execution & CI enforcement
- <a id="verify-r06"></a>**VERIFY-R06. Check vs. fix separation:** Check commands do not rewrite assessed files; expose checking and autofixing as separate invocations.
- <a id="verify-r07"></a>**VERIFY-R07. Consistent local & CI checks:** Where CI applies, local and CI runs use the same pinned configuration and documented commands (document necessary environment differences). Pin third-party unverified or privileged/release CI actions by full commit SHA (`uses: owner/repo@<40-char-sha>`); well-audited official actions (e.g., `actions/checkout@v4`) may use pinned major/release versions on low-risk repositories unless stricter SHA pinning is adopted.
- <a id="verify-r08"></a>**VERIFY-R08. Blocking CI gates with reliable failure propagation:** New production repos (and existing repos where adopted) expose authoritative required checks through the existing task runner in blocking CI that fail when a check fails, unexpectedly selects nothing, or is missing/unexpectedly skipped; avoid `continue-on-error: true` on required steps and never mask failures with `|| true` or `|| :` (independent components may have separate commands; treating a check as inapplicable requires an explicit decision).
- <a id="verify-r11"></a>**VERIFY-R11. Adopted merge protection:** Where a blocking merge gate is required, repository merge-protection settings enforce it, and guidance defines the verified revision and permitted bypasses.

### Verification facilities
- <a id="verify-r12"></a>**VERIFY-R12. Repeatable, observable consumer checks:** Critical workflows have independently repeatable verification procedures using controlled inputs, documented configuration, isolated data, and real consumer interfaces that report failed assertions clearly with a nonzero exit status (executable by another agent without a human relaying observations).
- <a id="verify-r14"></a>**VERIFY-R14. Complete and current verification instructions:** Verification instructions match current behaviour and state exact commands, working directories, prerequisites, expected results, and cleanup.

## Triggered actions

### Safeguards & consolidation
- <a id="verify-a02"></a>**VERIFY-A02. Inspect static enforcement before extending:** Check effective coverage, config, and failure propagation of existing commands before adding rules.
- <a id="verify-a03"></a>**VERIFY-A03. Demonstrate affected rules & safeguards:** Demonstrate rejection of a representative invalid case for the intended reason plus a passing valid control once implementation stabilizes (existing checks, retained evidence, or bounded executable examples suffice; no permanent mutation tests required).
- <a id="verify-a04"></a>**VERIFY-A04. Exercise affected entry points:** Exercise entry points where integration can change the affected rule.
- <a id="verify-a06"></a>**VERIFY-A06. Preserve protection during consolidation:** When consolidating code or tests, drop obsolete internal coverage while retaining distinct behavioural protections (see [Replace tests after consolidation](#replace-tests-after-consolidation)).
- <a id="verify-a07"></a>**VERIFY-A07. Preserve review & checking obligations:** Review changes to workflow selection, checking scope, suppressions, and baseline allowlists (including `deslop-please --update-allow` additions); never weaken checks or silently baseline new violations merely to pass.

### Gates & delivery
- <a id="verify-a08"></a>**VERIFY-A08. Verify gate enforcement on new gates or audits:** Inspect workflow pinning, `continue-on-error`, and failure propagation on every workflow edit; reserve live three-path gate failure drills (check fails, unexpectedly selects nothing, or is missing/skipped) plus remote merge-protection verification for new gate setups or periodic audits.
- <a id="verify-a09"></a>**VERIFY-A09. Complete required checks for delivered revision:** Ensure all applicable unconditional, component, and cross-component required checks pass on the delivered revision via blocking PR CI (or local parity when CI cannot run them)—avoid duplicating identical slow suites locally and in CI. Separate passed, failed, skipped, unavailable, and empty checks when reporting results and limits.
- <a id="verify-a10"></a>**VERIFY-A10. Run consumer-facing verification:** Run documented procedures through real consumer interfaces (API responses, browser results, persistent state, CLI output, or generated artifacts) when affected and not already covered by PR CI.

## Key mechanisms and assessment checks

- **Automated baseline:** When installed, run `deslop-please` per [automated checkers](../select-relevant-standards.md#automated-checkers), keeping `--update-allow` out of check invocations (`VERIFY-R06`).
- **Effective config & failure propagation (`VERIFY-R02..R03`, `R06..R08`, `R11`):**
  - Trace authoritative commands from working directory through file discovery, overrides, shell pipelines, and wrappers for swallowed exit codes or silent autofix flags.
  - Remember GitHub accepts `skipped` or `neutral` required statuses—use one unconditional required job or an aggregate gate that runs even when dependencies fail/skip. Static workflow inspection never proves remote branch protection.
- **Consumer-facing evidence (`VERIFY-R12`, `R14`):**
  - Match evidence to the failure: pure logic → focused unit tests; generated artifacts → inspect actual rendered output; local dependency substitutes → disclose differences from real dependency; external providers → mocks only test adapter assumptions.
  - Reuse existing commands/tools before building custom drivers or dashboards; retain checked revision, commands, results, and limits in the existing task/review record without inventing a new tracker.
- **Stochastic and model-backed evaluation (`VERIFY-R18`):**
  - Check for benchmark/gold-set contamination inside prompts, few-shot examples, or test fixtures; verify deterministic schema/boundary checks run before or independently of quality scores; reject circular unanchored LLM-as-judge grading lacking independent gold labels or deterministic rubrics, single-sample pass claims on high-variance outputs, and missing call/spend/timeout caps in runner code.

<a id="verification-cadence"></a>
### Verification cadence
Default execution timing within adopted or instructed scope (repository `AGENTS.md` and CI config may tighten or split lanes; probabilistic checks never substitute for adopted deterministic gates per `VERIFY-R04` and `VERIFY-A09`):

| Stage | Deterministic (fast) | Deterministic (slow / integration) | Probabilistic / judgment |
|---|---|---|---|
| **Inner edit loop** *(local, while coding)* | Focused unit tests and targeted lint/format/type checks on touched files. | Only when touching the affected boundary (real DB via [DATA-A01](data.md#data-a01), affected entry points via `VERIFY-A04`). | Compare structural alternatives only before consequential module changes ([DESIGN-A02](design.md#design-a02)). Do not run `deslop-please`, `VERIFY-A03` probes, `DOCS-A01`, `DESIGN-A01`, or audits mid-edit. |
| **Pre-PR / shipping readiness** *(local before push)* | Fast checks on touched/affected scope (lint, format, strict types, `deslop-please`, link/workflow hygiene); `VERIFY-A03` / `DESIGN-A03` bypass + valid-control probes once implementation stabilizes. | Targeted consumer/artifact smoke checks (`VERIFY-A10`, [OPS](operations.md)) when CI cannot run them; [DATA-R06](data.md#data-r06) populated-data migration check when storage formats change; full adopted `Production` checks on `Lightweight`-to-`Production` promotion PRs ([SETUP-A02](setup.md#setup-a02)). | Shipping README diff check ([DOCS-A01](documentation.md#docs-a01)), scope/suppression/allowlist review (`VERIFY-A07`), semantic walkthrough for changed agent instructions ([AGENT-A01](agent-instructions.md#agent-a01)), plus bounded fresh-agent exercise when material skill uncertainty remains. Do not duplicate slow full-matrix/Playwright suites locally when PR CI runs them. |
| **PR CI & blocking merge gate** *(every PR to protected branch)* | All adopted unconditional and affected-component checks in blocking CI (`VERIFY-R07`, `VERIFY-R08`, `VERIFY-R11`, [SETUP-R10, R12](setup.md#setup-r10)), including workflow hygiene checks on workflow edits (`VERIFY-A08`). | Adopted integration, real-DB, `DATA-R06` populated-data migration tests, built/installed-artifact checks ([OPS](operations.md)), production builds, and critical Playwright suites ([SETUP-R09](setup.md#setup-r09)). | Fresh non-author independent review on the **CI-green** pinned head per repository policy (refresh if edited afterward), assessing requirement/spec conformance (missing, wrong, or unrequested scope) separately from standards/maintainability conformance so passing one axis does not mask failing the other, plus recurring-mistake assessment ([DESIGN-A01](design.md#design-a01)) during review/post-fix reflection. Never make probabilistic reviews blocking CI steps unless explicitly adopted. |
| **Release / periodic maintenance** | Inspect and prune resolved `deslop-please` allowlist entries (`fixed_allowed` via `--json`). | [DATA-R07](data.md#data-r07) backup/restore drills, `scheduled`/`release` `external-network` and full compatibility matrices (`audit-tests`), and periodic `VERIFY-A08` gate audits. | On-demand or periodic `audit-codebase` and `audit-tests` reviews (never prerequisites for ordinary coding). |

<a id="replace-tests-after-consolidation"></a>
### Replace tests after consolidation
Retire checks of removed helpers, internal call choreography, or redundant mocks that protect no remaining contract. Move distinct outcomes and error scenarios through the surviving public interface while keeping economical focused checks for distinct algorithms, protocols, security rules, and integration failures. Trace retained assertions through real production paths—a green suite after deletion does not prove removed coverage was redundant. For detailed pruning and test-credibility audits, use `audit-tests`. Adapted guidance retains [attribution and license](../../THIRD-PARTY-NOTICES.md).
