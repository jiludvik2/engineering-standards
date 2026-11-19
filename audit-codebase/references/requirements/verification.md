# Verification requirements

Select applicable groups through the [standards selector](../select-relevant-standards.md). Apply its [applicability and reference types](../select-relevant-standards.md#applicability). Section conditions remain part of each requirement when cited alone.

These requirements define general properties of checks and verification across topics. Topic-specific areas define the verification obligations for their own outcomes, such as domain invariants, persistence recovery, or communication compatibility. This document defines the shared properties of those checks, within the adopted scope and each clause's conditions.

## Check scope and credibility

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-026"></a>
<a id="check-scope-and-credibility"></a>
<a id="standard-2-checks-provide-credible-evidence-and-enforce-adopted-gates"></a>
<a id="verify-r01"></a>
### VERIFY-R01. Traceable protection for important rules

Existing code, configuration, or verification guidance identifies how production code protects each important rule, where protection is enforced, and which check exercises it. It also identifies what still needs judgment. A separate registry or checklist for each rule is not required.

Enforcement and verification: [Trace rule protection, VERIFY-M04](../actions-and-methods/verification.md#verify-m04).

<a id="cs-027"></a>
<a id="verify-r02"></a>
### VERIFY-R02. Explicit checking scope

Each check has an identifiable scope of source paths or behaviours. Its actual source selection, discovery configuration, relevant failure cases, exclusions, and limitations are identifiable. Effective configuration, including overrides and loaded plugins, provides the checking strength required by adopted policy over the intended paths.

Enforcement and verification: [Effective configuration and coverage, VERIFY-M02](../actions-and-methods/verification.md#verify-m02).

<a id="cs-035"></a>
<a id="verify-r03"></a>
### VERIFY-R03. Justified checking exceptions

Suppressions, exclusions, and disabled diagnostics are narrow, justified, and reviewable. Where the adopted tools support these controls, suppressions identify the affected diagnostic and unused-suppression diagnostics are enabled.

Enforcement and verification: [Effective configuration and coverage, VERIFY-M02](../actions-and-methods/verification.md#verify-m02).

<a id="cs-036"></a>
<a id="verify-r04"></a>
### VERIFY-R04. Checks suited to their claimed properties

Checks can establish the properties they claim to verify. Static results do not establish runtime, integration, or persistence guarantees beyond the check's capabilities.

Enforcement and verification: [Check effectiveness and expected results, VERIFY-M01](../actions-and-methods/verification.md#verify-m01).

Required actions, when triggered: [Demonstrate changed safeguards, VERIFY-A03](../actions-and-methods/verification.md#verify-a03).

<a id="cs-038"></a>
<a id="verify-r05"></a>
### VERIFY-R05. Independent expected results

Checks use expected outcomes justified by accepted requirements, known examples, or an independent contract. Expected results are not derived solely from the implementation under test.

Enforcement and verification: [Check effectiveness and expected results, VERIFY-M01](../actions-and-methods/verification.md#verify-m01).

Required actions, when triggered: [Demonstrate changed safeguards, VERIFY-A03](../actions-and-methods/verification.md#verify-a03).


## Check execution

Apply these properties within the adopted or explicitly instructed scope. These are not limited to new repositories.

<a id="dd-008"></a>
<a id="verify-r06"></a>
### VERIFY-R06. Checks separated from rewriting commands

Check invocations do not rewrite the files they assess. Tools that also offer automatic fixes expose checking and fixing as separate invocations. Normal caches, temporary test data, and verification outputs are permitted.

Enforcement and verification: [Command execution and failure propagation, VERIFY-M03](../actions-and-methods/verification.md#verify-m03).


## CI and merge enforcement

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-031"></a>
<a id="ci-and-merge-enforcement"></a>
<a id="verify-r07"></a>
### VERIFY-R07. Consistent local and CI checks

Where CI checks apply, local and CI runs use the same pinned configuration and documented commands. Necessary environment differences are documented.

Enforcement and verification: [Local checks and merge enforcement, VERIFY-M03](../actions-and-methods/verification.md#verify-m03).

Required actions, when triggered: [Verify changed or audited gates, VERIFY-A08](../actions-and-methods/verification.md#verify-a08).

<a id="cs-032"></a>
<a id="verify-r08"></a>
### VERIFY-R08. Adopted blocking CI gates

New production repositories have required blocking CI checks. A failed required check prevents merging. Existing repositories have this obligation only where blocking CI requirements have been adopted.

Enforcement and verification: [Local checks and merge enforcement, VERIFY-M03](../actions-and-methods/verification.md#verify-m03).

Required actions, when triggered: [Verify changed or audited gates, VERIFY-A08](../actions-and-methods/verification.md#verify-a08).

<a id="cs-033"></a>
<a id="verify-r09"></a>
### VERIFY-R09. Meaningful gate results

A blocking gate fails when a required check fails or unexpectedly selects nothing. Missing, cancelled, failed, or unexpectedly skipped required results do not count as success. Treating a check as inapplicable requires an explicit decision.

Enforcement and verification: [Local checks and merge enforcement, VERIFY-M03](../actions-and-methods/verification.md#verify-m03).

Required actions, when triggered: [Verify changed or audited gates, VERIFY-A08](../actions-and-methods/verification.md#verify-a08).

<a id="cs-039"></a>
<a id="verify-r10"></a>
### VERIFY-R10. Authoritative required-check commands

Required checks have documented, authoritative commands through the existing task runner, with their coverage and applicability explicit. Independent components may use separate commands. Sharing a repository alone does not require a single repository-wide command. Commands and their wrappers propagate every applicable required-check failure to the caller. Where CI requirements apply, CI runs the same pinned checks and configuration.

Enforcement and verification: [Local checks and merge enforcement, VERIFY-M03](../actions-and-methods/verification.md#verify-m03).

Required actions, when triggered: [Verify changed or audited gates, VERIFY-A08](../actions-and-methods/verification.md#verify-a08).

<a id="cs-041"></a>
<a id="verify-r11"></a>
### VERIFY-R11. Adopted merge protection

Where a blocking merge gate is required, the repository's merge-protection settings require that gate. Repository guidance defines which revision is verified and which bypasses are permitted.

Enforcement and verification: [Local checks and merge enforcement, VERIFY-M03](../actions-and-methods/verification.md#verify-m03).

Required actions, when triggered: [Verify changed or audited gates, VERIFY-A08](../actions-and-methods/verification.md#verify-a08).


## Verification facilities

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-043"></a>
<a id="standard-3-critical-behaviour-can-be-exercised-and-observed"></a>
<a id="verify-r12"></a>
### VERIFY-R12. Repeatable critical workflows

Critical workflows have a repeatable verification procedure that uses isolated data and the existing interfaces used by their consumers. The resulting state can be inspected to distinguish success from failure. Existing commands and verification tools are reused where suitable.

Enforcement and verification: [Consumer-facing verification, VERIFY-M05](../actions-and-methods/verification.md#verify-m05).

<a id="cs-044"></a>
<a id="verify-r13"></a>
### VERIFY-R13. Repeatable inputs and configuration

Verification has repeatable inputs and documented configuration requirements.

Enforcement and verification: [Repeatable verification instructions, VERIFY-M07](../actions-and-methods/verification.md#verify-m07).

<a id="cs-045"></a>
<a id="verify-r14"></a>
### VERIFY-R14. Complete verification instructions

Verification instructions state exact commands, working directories, prerequisites, expected results, and cleanup.

Enforcement and verification: [Repeatable verification instructions, VERIFY-M07](../actions-and-methods/verification.md#verify-m07).

<a id="cs-049"></a>
<a id="verify-r15"></a>
### VERIFY-R15. Current verification instructions

Verification instructions match the supported behaviour and controls they describe.

Enforcement and verification: [Repeatable verification instructions, VERIFY-M07](../actions-and-methods/verification.md#verify-m07).

<a id="cs-053"></a>
<a id="verify-r16"></a>
### VERIFY-R16. Independently repeatable instructions

Verification instructions let another agent independently execute the check and inspect enough of its result to judge success or failure, without a human relaying observations.

Enforcement and verification: [Repeatable verification instructions, VERIFY-M07](../actions-and-methods/verification.md#verify-m07).

Related requirements: [usable repository guidance, DOCS-R02](documentation.md#docs-r02) and, for agent instructions, [AGENT-R01](agent-instructions.md#agent-r01). These complement the verification-specific properties in VERIFY-R14 through VERIFY-R16.

<a id="cs-055"></a>
<a id="verify-r17"></a>
### VERIFY-R17. Observable executable verification failure

When a required assertion fails, an executable verification procedure reports the failure clearly and returns a nonzero exit status.

Enforcement and verification: [Command execution and failure propagation, VERIFY-M03](../actions-and-methods/verification.md#verify-m03).
