# Runtime operation and observability actions and methods

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

## Methods

<a id="ops-m01"></a>
### OPS-M01. Verify the actual built or installed artifact

Where packaging or deployment materially changes supported execution, select evidence from the
actual built or installed artifact, including its runtime files, dependencies, and startup configuration.
Use the existing build, install, and run mechanisms within the task's permissions. Identify the
artifact or version and supported environment exercised. Build success and checkout-only tests do
not establish the installed workflow. Assessment may inspect relevant retained artifact evidence;
it does not authorise installations or deployments. This is not a fresh-environment test for every
change or a requirement for containers or a new release platform.

Select evidence for the failure being prevented. These examples do not mandate a test distribution. Tool names are examples for existing repositories. Applicable new-repository requirements govern selected tools. Combine layers only when they detect distinct failures, and preserve required repository checks.

| Possible failure | Evidence to select |
|---|---|
| An installed or built application omits a runtime file or dependency available in the checkout | Exercise the supported entry point using the actual artifact and runtime dependencies. Where relevant, run outside the source checkout to expose accidental reliance on development files or dependencies. |

<a id="ops-m02"></a>
<a id="assess-failure-diagnostics"></a>
### OPS-M02. Assess failure diagnostics

For [OPS-R01](../requirements/operations.md#ops-r01), assess diagnostics against the person or process that must locate and resolve the failure:

1. Select representative failures at consequential boundaries. Identify what the recipient needs to locate the failed operation and choose a next action.
2. Inspect the actual error response, log, or command output. Check the cause, affected operation, useful context, and correlation across boundaries where needed.
3. Identify sensitive values from the system's data and credential contracts. Trace what each relevant output destination receives, including nested errors and upstream responses.
4. Where a probe is permitted, use harmless synthetic secret values. Confirm that useful context remains and that the protected values do not appear in the inspected outputs.

A log entry's presence proves neither useful context nor safe content. Avoid requiring full payloads when identifiers and selected fields locate the problem.
Report destinations and failure paths not inspected. A formatting test alone does not establish that production callers emit the intended diagnostic.

<a id="ops-m03"></a>
<a id="detect-and-respond-to-unattended-production-failures"></a>
### OPS-M03. Detect and respond to unattended production failures

For [OPS-R02](../requirements/operations.md#ops-r02), identify the consequential outcome that unattended work must produce and when it must be available.
A nightly import may need a completed data set by morning. A running scheduler does not prove that import happened.
Choose completion records, freshness checks, progress signals, or another mechanism that detects the relevant missed, stalled, or failed work.
A success signal needs to represent the promised outcome, rather than only process startup or receipt of work.

Identify which failures the detection and notification path must survive. A freshness checker that
depends on the failed scheduler cannot establish detection of that scheduler's absence. Examine
relevant shared processes, services, and delivery dependencies. Where needed for the accepted failure scope, use an existing independent signal, separate execution
path, or reliable scheduled human check. Separate monitoring infrastructure is not universal.

Detection needs a destination that a responsible person or automated responder receives in time to meet the accepted need.
Stored logs can support diagnosis, but unread errors do not establish detection and response.
Define what the responder does and how completion or failure of recovery becomes known.
Compare detection delay, response delay, and recovery time together with the accepted deadline.
Where automatic response retries an effect, preserve [retry and uncertain-outcome safety](data.md#data-m03).
Choose escalation or another recovery route where the accepted need requires one.
The requirement prescribes no dashboard, paging service, broker, deployment platform, or universal monitoring schedule.

<a id="ops-m04"></a>
<a id="assess-detection-and-response"></a>
### OPS-M04. Assess detection and response

1. Establish the expected outcome or freshness, consequential failure conditions, responsible responder, and accepted detection and recovery timing.
2. Trace evidence of completion and progress. Check whether a healthy process can conceal a missed run, stale result, or stalled operation.
3. Inspect how detection reaches the responder and how the response's completion or failure becomes observable. Check common dependencies against the failure being detected and whether the complete path can meet the accepted timing.
4. Select source, retained results, or a permitted isolated exercise for a representative missed or stalled outcome and a valid completed control. Where relevant, include failure of a shared scheduler or service, rather than only failure of the work while its detector remains healthy. Inspect the full detection and response path relevant to the claim.
5. Report the conditions, destinations, and response paths established by the evidence, and those still unverified.

Apply [VERIFY-A03](verification.md#verify-a03) and [VERIFY-A04](verification.md#verify-a04) for changed safeguards and affected entry points under their existing conditions.
Apply [VERIFY-A10](verification.md#verify-a10) when the task requires consumer-facing execution.
Assessment alone does not require execution or authorize fault injection, notifications, or recovery actions against production.
A configured notification destination alone does not prove delivery or timely response.

Select evidence for the failure being prevented. These examples do not mandate a test distribution. Tool names are examples for existing repositories. Applicable new-repository requirements govern selected tools. Combine layers only when they detect distinct failures, and preserve required repository checks.

| Possible failure | Evidence to select |
|---|---|
| A scheduled job never starts or a worker stalls while its process stays alive | Exercise a missed or stalled outcome in an isolated or otherwise permitted setting. Inspect timely detection, delivery to the responsible responder, and observable response and recovery results. |
