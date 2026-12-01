# Verification standards

Shared properties of checks, gates, and verification facilities across all areas; see [governance](../governance.md).

## Requirements

### Check scope and credibility
- <a id="verify-r01"></a>**VERIFY-R01. Traceable protection:** Code, config, or guidance identifies how each important rule is protected, where enforcement lives, which check exercises it, and what still needs judgment (no separate registry required).
- <a id="verify-r02"></a>**VERIFY-R02. Explicit checking scope:** Each check's selected paths, discovery rules, exclusions, overrides, loaded plugins, and limits are identifiable and deliver adopted checking strength.
- <a id="verify-r03"></a>**VERIFY-R03. Justified exceptions:** Suppressions, exclusions, and disabled diagnostics are narrow, justified, and reviewable; avoid bare suppressions (`# type: ignore`, `# noqa`, `@ts-ignore`, `@ts-nocheck`, bare `eslint-disable`), name specific diagnostics, and enable unused-suppression checks where supported. Committed per-diagnostic baseline allowlists (such as `deslop-please --allow <path>` listing exact `<lint> <key>` entries so legacy debt is suppressed while new violations still fail) satisfy narrow, reviewable legacy suppression even when fixing an allowed entry does not fail CI (`fixed_allowed` stays inspectable via `--json`).
- <a id="verify-r04"></a>**VERIFY-R04. Checks suited to claims:** Checks establish the properties they claim (static checks do not prove runtime, integration, or persistence guarantees).
- <a id="verify-r05"></a>**VERIFY-R05. Independent expected results:** Expected outcomes come from accepted requirements, known examples, or independent contracts—not derived solely from the implementation under test.

### Check execution & CI enforcement
- <a id="verify-r06"></a>**VERIFY-R06. Check vs. fix separation:** Check commands do not rewrite assessed files; expose checking and autofixing as separate invocations.
- <a id="verify-r07"></a>**VERIFY-R07. Consistent local & CI checks:** Where CI applies, local and CI runs use the same pinned configuration, commit-SHA-pinned third-party CI actions (`uses: owner/repo@<40-char-sha>`), and documented commands (document necessary environment differences).
- <a id="verify-r08"></a>**VERIFY-R08. Adopted blocking CI gates:** New production repos have required blocking CI checks; existing repos have this obligation only where adopted.
- <a id="verify-r09"></a>**VERIFY-R09. Meaningful gate results:** Blocking gates fail when a required check fails or unexpectedly selects nothing; avoid `continue-on-error: true` on required steps; missing, cancelled, or unexpectedly skipped results never count as success; treating a check as inapplicable requires an explicit decision.
- <a id="verify-r10"></a>**VERIFY-R10. Authoritative required-check commands:** Expose required checks through the existing task runner with explicit coverage/applicability and reliable failure propagation (never mask failures with `|| true` or `|| :`; independent components may have separate commands).
- <a id="verify-r11"></a>**VERIFY-R11. Adopted merge protection:** Where a blocking merge gate is required, repository merge-protection settings enforce it, and guidance defines the verified revision and permitted bypasses.

### Verification facilities
- <a id="verify-r12"></a>**VERIFY-R12. Repeatable critical workflows:** Critical workflows have a repeatable verification procedure using isolated data and real consumer interfaces with inspectable state.
- <a id="verify-r13"></a>**VERIFY-R13. Repeatable inputs & config:** Verification uses repeatable inputs and documented configuration requirements.
- <a id="verify-r14"></a>**VERIFY-R14. Complete instructions:** State exact commands, working directories, prerequisites, expected results, and cleanup.
- <a id="verify-r15"></a>**VERIFY-R15. Current instructions:** Verification instructions match current supported behaviour and controls.
- <a id="verify-r16"></a>**VERIFY-R16. Independently repeatable:** Another agent can execute the check and judge pass/fail without a human relaying observations.
- <a id="verify-r17"></a>**VERIFY-R17. Observable failure:** Executable verification procedures report failed assertions clearly and return a nonzero exit status.

## Triggered actions

### Safeguards & consolidation
- <a id="verify-a01"></a>**VERIFY-A01. Use accepted meaning:** Base safeguards and expected outcomes on accepted requirements; separate intent, implementation, and observed results.
- <a id="verify-a02"></a>**VERIFY-A02. Inspect static enforcement before extending:** Check effective coverage, config, and failure propagation of existing commands before adding rules.
- <a id="verify-a03"></a>**VERIFY-A03. Demonstrate affected rules & safeguards:** Demonstrate rejection of a representative invalid case for the intended reason plus a passing valid control (existing checks, retained evidence, or bounded executable examples suffice; no permanent mutation tests required).
- <a id="verify-a04"></a>**VERIFY-A04. Exercise affected entry points:** Exercise entry points where integration can change the affected rule.
- <a id="verify-a05"></a>**VERIFY-A05. Run relevant development checks:** Run relevant checks during development.
- <a id="verify-a06"></a>**VERIFY-A06. Preserve protection during consolidation:** When consolidating code or tests, drop obsolete internal coverage while retaining distinct behavioural protections (see [Replace tests after consolidation](#replace-tests-after-consolidation)).
- <a id="verify-a07"></a>**VERIFY-A07. Preserve review & checking obligations:** Review changes to workflow selection, checking scope, suppressions, and baseline allowlists (including `deslop-please --update-allow` additions); never weaken checks or silently baseline new violations merely to pass.

### Gates & delivery
- <a id="verify-a08"></a>**VERIFY-A08. Verify gate enforcement when changed/audited:** Test three failure paths—required check fails, unexpectedly selects nothing, or is missing/unexpectedly skipped—and confirm remote merge-protection settings separately.
- <a id="verify-a09"></a>**VERIFY-A09. Complete required checks for delivered revision:** Run all applicable unconditional, component, and cross-component required checks on the delivered revision (focused local probes do not replace required gates).
- <a id="verify-a10"></a>**VERIFY-A10. Run consumer-facing verification:** Run documented procedures through real consumer interfaces and inspect API responses, browser results, persistent state, CLI output, or generated artifacts.
- <a id="verify-a11"></a>**VERIFY-A11. Report actual results & limits:** Separate passed, failed, skipped, unavailable, and empty checks; state what mocks, skips, and bounded checks leave unverified.
- <a id="verify-a12"></a>**VERIFY-A12. Retain evidence in existing record:** Record revision, command, result, and limits in the existing task/review record without inventing a new tracker.

## Key mechanisms and assessment checks

- **Architectural first pass:** When `deslop-please` is installed on Rust, TypeScript/JavaScript, Go, or Python codebases, run `deslop-please --json` (or `--allow <path> --json` if a baseline allowlist is committed) for architectural lints; keep `--update-allow` out of check invocations (`VERIFY-R06`).
- **Effective config & failure propagation (`VERIFY-R02..R03`, `R06..R11`):**
  - Trace authoritative commands from working directory through file discovery, overrides, shell pipelines, and wrappers for swallowed exit codes or silent autofix flags.
  - Remember GitHub accepts `skipped` or `neutral` required statuses—use one unconditional required job or an aggregate gate that runs even when dependencies fail/skip. A workflow file alone never proves remote branch protection.
- **Consumer-facing evidence (`VERIFY-R12..R17`):**
  - Match evidence to the failure: pure logic → focused unit tests; generated artifacts → inspect actual rendered output; local dependency substitutes → disclose differences from real dependency; external providers → mocks only test adapter assumptions.
  - Reuse existing commands/tools before building custom drivers or dashboards.

<a id="replace-tests-after-consolidation"></a>
### Replace tests after consolidation
Retire checks of removed helpers, internal call choreography, or redundant mocks that protect no remaining contract. Move distinct outcomes and error scenarios through the surviving public interface while keeping economical focused checks for distinct algorithms, protocols, security rules, and integration failures. Trace retained assertions through real production paths—a green suite after deletion does not prove removed coverage was redundant. For detailed Python/React/Next.js pruning, use `audit-tests`. Adapted guidance retains [attribution and license](../../THIRD-PARTY-NOTICES.md).
