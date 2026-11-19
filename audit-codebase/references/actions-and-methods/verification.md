# Verification actions and methods

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

## Actions

<a id="implement-or-change-safeguards"></a>
<a id="prepare-static-enforcement"></a>
### Prepare and demonstrate safeguards

<a id="verify-a01"></a>
#### VERIFY-A01. Use accepted meaning and distinguish evidence

Base safeguards and expected results on accepted requirements. Distinguish intended behaviour, implemented behaviour, and observed results.

<a id="verify-a02"></a>
#### VERIFY-A02. Inspect adopted static enforcement before extending it

When adding or changing static enforcement, first inspect the intended source coverage, effective configuration, and failure propagation of the existing adopted commands. Close relevant gaps within the authorised scope before adding specialised rules. Read-only assessments report gaps without repairing them. New tools or changes to required checking policy in an existing repository still need requested adoption. Apply the [accepted-meaning and evidence action](#verify-a01) within its safeguard scope.

<a id="wp-002"></a>
<a id="verify-a03"></a>
#### VERIFY-A03. Demonstrate affected rules and changed safeguards

For rules whose accepted behaviour or enforcement this task could change, demonstrate rejection of a representative invalid case for the intended reason. Confirm a valid control succeeds. Do the same for new or materially changed safeguards, including structural protections. Existing checks run on the relevant revision can supply this evidence when they exercise those cases. Retained evidence or a bounded executable example is also sufficient. Moving code alone does not require new demonstration machinery. Permanent mutation tests are not required for every check.

<a id="wp-003"></a>
<a id="verify-a04"></a>
#### VERIFY-A04. Exercise affected entry points

Exercise entry points where integration can change the affected rule.

<a id="preserve-protection-and-review-obligations"></a>
### Development and consolidation

<a id="wp-005"></a>
<a id="verify-a05"></a>
#### VERIFY-A05. Run relevant development checks

Run relevant checks during development.

<a id="wp-013"></a>
<a id="verify-a06"></a>
#### VERIFY-A06. Preserve protection during consolidation

When consolidating implementations or tests, remove obsolete coverage and retain distinct behavioural protections.

Use the [test replacement method](#replace-tests-after-consolidation) for practical choices and evidence limits.

<a id="wp-015"></a>
<a id="verify-a07"></a>
#### VERIFY-A07. Preserve review and checking obligations

Preserve existing review requirements. Review changes to workflow selection, checking scope, and suppressions. Do not weaken scope or expected results merely to obtain a pass.

<a id="introduce-change-or-audit-gates"></a>
### Introduce, change, or audit gates

<a id="wp-010"></a>
<a id="verify-a08"></a>
#### VERIFY-A08. Verify gate enforcement when it changes

When introducing or materially changing a blocking gate or its protection settings, test the applicable failure paths:

- A required check fails.
- A check unexpectedly selects nothing.
- A required job is missing or unexpectedly skipped.

Confirm actual merge-protection settings separately. Apply this procedure to an explicitly requested gate audit too. For ordinary feature work, use [VERIFY-A09](#verify-a09). Reuse earlier enforcement evidence only for unchanged mechanisms and settings that it covers. A passing gate test does not establish that the repository requires the gate.

<a id="verify-and-deliver"></a>
### Verify and deliver

<a id="wp-006"></a>
<a id="wp-009"></a>
<a id="verify-a09"></a>
#### VERIFY-A09. Complete required checks for the relevant revision

Before delivery, run every check required by the repository's adopted policy for the change and revision being delivered. Include unconditional repository-wide checks and applicable component and cross-component checks. Focused local checks do not replace that required set. Component independence does not authorise narrowing existing required coverage.

For adopted production checking requirements, use successful results for the revision the repository requires. Missing, cancelled, failed, or unexpectedly skipped results do not count as success. Record an explicit decision for an inapplicable check. Replace stale results when the relevant revision changes.

<a id="wp-011"></a>
<a id="verify-a10"></a>
#### VERIFY-A10. Run consumer-facing verification

Run the verification procedure from its documented prerequisites. Exercise the consumer's interface and inspect the relevant API response, browser result, persistent state, CLI output, or generated artifact.

<a id="wp-007"></a>
<a id="verify-a11"></a>
#### VERIFY-A11. Report actual results and limits

Distinguish passed, failed, skipped, unavailable, and empty checks. State what mocks, unavailable services, and bounded checks leave unverified. Do not report unavailable or skipped checks as successful verification.

<a id="wp-012"></a>
<a id="verify-a12"></a>
#### VERIFY-A12. Retain evidence in the existing record

If the task has a record, retain the revision, command, observed result, and relevant evidence there. Do not create another record merely to satisfy this procedure.

## Methods

<a id="check-effectiveness-and-expected-results"></a>
<a id="evidence-limits"></a>
<a id="verify-m01"></a>
### VERIFY-M01. Evidence credibility and limits

The evidence limits in this method also support assessment and explanation reports.

Use this section to implement, change, or assess an automated safeguard. For new or materially changed safeguards, apply [VERIFY-A03](#verify-a03) to demonstrate their effectiveness.

Use static checks for properties they can establish and behavioural or integration checks for runtime guarantees, as required by [VERIFY-R04](../requirements/verification.md#verify-r04).

Under [VERIFY-R05](../requirements/verification.md#verify-r05), justify expected outcomes independently of the implementation under test. Tests may still reuse production routing, setup, and serialization.

Define scope and exclusions under [VERIFY-R02](../requirements/verification.md#verify-r02). Rejecting an injected fault proves detection of that fault, not complete coverage. Consider permanent mutation tests, property-based tests, generated contracts, or architecture checks only for demonstrated gaps.

Code can enforce a rule without establishing that the rule is correct. Passing checks do not settle unresolved business decisions. Structural prevention still needs checks and observable verification.

Passing commands establish no coverage of excluded code. Screenshots, mocks, and assertions support only the claims they exercise. Content collection does not establish application behaviour. Concurrency limits are covered in [persistence guidance](data.md#data-m01).

<a id="effective-configuration-and-coverage"></a>
<a id="verify-m02"></a>
### VERIFY-M02. Effective configuration and coverage

For [VERIFY-R02](../requirements/verification.md#verify-r02), trace the authoritative command from its working directory through selected paths, discovery rules, inherited configuration, exclusions, and per-file overrides. Inspect the effective strictness and enabled diagnostics required by adopted policy. A strict setting in one file does not establish that another file receives it. A declared plugin does not establish that the checker loads it. Use supported native configuration or file-discovery diagnostics where available.

For [VERIFY-R03](../requirements/verification.md#verify-r03), use the adopted tool's supported diagnostic-specific suppression controls and unused-suppression diagnostics. Inspect broad file or module exceptions and overrides that disable checks. Keep justified exceptions limited to the affected diagnostic and code. Do not add a custom suppression parser when supported native checks meet the need.

When [VERIFY-A03](#verify-a03) applies, choose an invalid case in the intended checking scope and a valid control. For changed suppression safeguards, include an obsolete or overly broad exception where the supported tool can detect it. Static configuration inspection establishes configured coverage, not the files actually selected in an unrecorded run.

<a id="local-execution-and-ci-enforcement"></a>
<a id="verify-m03"></a>
### VERIFY-M03. Local execution and CI enforcement

Use this section when changing or assessing required-check commands or wrappers, or when introducing, materially changing, or explicitly auditing CI enforcement. For ordinary delivery, apply [VERIFY-A09](#verify-a09) under its stated conditions.

For [VERIFY-R06](../requirements/verification.md#verify-r06), keep checking and automatic correction as separate invocations. One tool can supply both modes. Inspect the actual command and wrapper options. A check must not silently enable a formatter or autofix mode that rewrites its assessed files. Caches, temporary test data, and verification outputs do not make a check a fixing command.

For a new standalone example without a runner, the optional [Python verification command](../examples/submit-order-in-python.md#add-a-verification-entry-point) supplies one. Preserve the actual repository's runner, required scope, and archive rules.

For [VERIFY-R10](../requirements/verification.md#verify-r10), expose the authoritative required-check commands through the existing task runner and make their coverage and applicability explicit. Apply [VERIFY-R07](../requirements/verification.md#verify-r07) to keep local and CI checks consistent. Local hooks may improve feedback but do not enforce remote merges. In an existing repository, adding a required command or CI policy needs requested adoption.

Trace required-check failures through subprocess calls, task-runner wrappers, shell commands, and CI configuration. Look for discarded exit codes, unconditional success, failure-masking command sequences, and pipelines that return only the final command's status. Select failure propagation appropriate to the actual shell and runner.

Separate component commands do not remove the need to enforce every applicable required result. Conditional selection must account for affected shared dependencies and cross-component contracts.

The gate must distinguish missing or skipped required work from success under [VERIFY-R09](../requirements/verification.md#verify-r09).

Choose a gate design for the adopted requirements:

- If one required job runs every required check without conditional skips and propagates each failure, use that job.
- If checks span conditional or parallel jobs, use an aggregate gate or equivalent platform enforcement that validates the expected results. Ensure an aggregate gate runs even when a dependency fails or is skipped.

Where blocking protection is required, configure it under [VERIFY-R11](../requirements/verification.md#verify-r11). Define whether verification covers the current base, an up-to-date branch, or a merge candidate. Document permitted bypasses. Changes to checking scope and suppressions remain subject to [VERIFY-A07](#verify-a07).

Required status names alone are insufficient. GitHub accepts successful, skipped, or neutral required statuses, and protection settings can permit bypasses. See [GitHub's branch protection documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

Static inspection can identify known failure masking and conditional coverage gaps. It does not establish actual execution, unexpected empty selection, environment equivalence, or remote merge protection. Use [VERIFY-A08](#verify-a08) to verify enforcement when its trigger applies.

<a id="verify-m04"></a>
### VERIFY-M04. Trace rule protection

For [VERIFY-R01](../requirements/verification.md#verify-r01), start with an important accepted rule. Locate the code or configuration that protects it, the paths that can bypass it, and the check that exercises its protection. Use existing source, configuration, or verification guidance; a separate catalogue is unnecessary.

Compare the check's expected outcome with the accepted rule and its actual source coverage. Distinguish a configured mechanism from recorded evidence that it ran. Identify decisions that still require domain knowledge or review. A link to a test alone establishes neither that the test protects the rule nor that it passed on the relevant revision.

<a id="standard-3-let-agents-operate-and-observe-the-application"></a>
<a id="consumer-facing-verification-and-diagnostics"></a>
<a id="verify-m05"></a>
### VERIFY-M05. Consumer-facing verification

Use this section to select evidence when changing or assessing behaviour, or to design a repeatable verification procedure. Required facilities are described by [VERIFY-R12](../requirements/verification.md#verify-r12) and [VERIFY-R14](../requirements/verification.md#verify-r14).

Reuse existing commands and procedures under [verification reuse guidance](#verify-m06). Apply [VERIFY-R17](../requirements/verification.md#verify-r17) to make failed assertions visible to callers. Keep prerequisites, inputs, and cleanup repeatable under [VERIFY-R13](../requirements/verification.md#verify-r13).

Select evidence for the failure being prevented. This table does not mandate a test distribution. Tool names are examples for existing repositories. Applicable setup requirements govern new repositories.

| Possible failure | Evidence to select |
|---|---|
| Wrong calculation or pure transition logic | Focused tests through the meaningful function or operation, using pytest or Vitest. |
| A generated artifact loses content or presentation | Inspection of the actual artifact and rendered output, with relevant assertions. |

Combine layers only when they detect distinct failures. Preserve required repository checks. Do not turn every check into a browser journey.

For a suitable local dependency substitute, use it where its behavior is adequate and identify
differences needing evidence from the real dependency. For another owned application, make the
caller's protocol expectations explicit; an adapter test does not establish transport, serialization
or failure handling. For an external provider, control nondeterminism at the existing integration
point. Mocks establish behavior under their assumptions, not the provider's actual contract.

For runtime packaging and deployment claims, use the [actual-artifact method](operations.md#ops-m01).

For communication claims, use the [bounded contract assessment](communication.md#comm-m09).

An existing verification skill can select procedures, supply prerequisites, and interpret evidence. Short feature guidance can link behaviour to existing controls. Neither a new skill nor a feature-document suite is universally required.

When the task requires consumer-facing verification, follow [VERIFY-A10](#verify-a10) to inspect consequential results.
Apply [VERIFY-A11](#verify-a11) and [VERIFY-A12](#verify-a12) to reporting and evidence retention. Keep instructions current and independently repeatable under [VERIFY-R15](../requirements/verification.md#verify-r15) and [VERIFY-R16](../requirements/verification.md#verify-r16). Failures need safe, actionable diagnostics under [OPS-R01](../requirements/operations.md#ops-r01).

<a id="replace-tests-after-consolidation"></a>
#### Replace tests after consolidation

For [VERIFY-A06](#verify-a06), retire checks of removed helpers, internal call sequences or mock
choreography when they protect no remaining contract. Move distinct outcomes and error scenarios
through the new interface; consolidate repeated proof while retaining economical focused checks
for distinct algorithms, protocols, security rules and integration failures.

Trace retained assertions through the actual production path. Passing new tests alone does not
establish replacement of old protection. Inspect representative wrong outcomes and important
failure paths using existing evidence or a focused check when uncertainty warrants it. Do not
require mutation testing for every deletion, preserve all tests by default or target a deletion quota.
Report what changed, what protection remains and material unverified claims through the active workflow.

For detailed test-value questions, use `audit-tests` when available, including its pruning guidance.
Ordinary consolidation does not require a separate suite audit. The optional
[job example](../examples/complete-a-job.md#consolidate-the-owning-operation) illustrates distinct protection.
Adapted guidance retains its [attribution and license](../../THIRD-PARTY-NOTICES.md).

Repeatability does not require a second agent on every change. The active workflow retains review and merge decisions.

<a id="reusing-verification-mechanics"></a>
<a id="verify-m06"></a>
### VERIFY-M06. Reusing verification mechanics

Reuse existing commands and tools before adding a custom CLI, dashboard, browser driver, or test framework. Extract repeated setup, fixtures, interactions, assertions, diagnostics, and cleanup when repetition warrants it.

<a id="verify-m07"></a>
### VERIFY-M07. Repeatable verification instructions

For [VERIFY-R13 through VERIFY-R16](../requirements/verification.md#verify-r13), inspect the instructions from the position of another agent with the documented prerequisites and no conversation history. Locate the working directory, exact command, required configuration and inputs, expected result, inspection steps, and cleanup. Compare these with the current supported interface and controls.

Use a walkthrough to identify missing prerequisites or ambiguous results. Where execution is required and permitted, follow the documented path with isolated inputs and inspect the outcome. Distinguish repeatable input construction from reliance on an undocumented local state. Keep required assertions observable under [VERIFY-R17](../requirements/verification.md#verify-r17).

Source review establishes instruction coverage and consistency. A retained run establishes what happened under its recorded inputs and revision. Neither establishes every environment or future run. Assessment alone does not require executing commands, installing prerequisites, or creating another verification record.
