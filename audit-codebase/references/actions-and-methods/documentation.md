# Repository documentation

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

## Repository documentation actions

### Change documentation

<a id="change-documentation-or-agent-instructions"></a>
<a id="docs-a01"></a>
#### DOCS-A01. Update and review affected repository documentation

When changing documentation or supported usage, review the affected human guidance and required references for accuracy, coverage, clarity, order, consistency, and handoffs. Update affected guidance in the same change when capabilities, entry points, prerequisites, commands, or supported behaviour change. Keep the README or established entry point accurate and its coverage relevant. Use links to maintained guidance rather than an exhaustive file inventory.

For README maintenance prompted by other implementation work, apply the [shipping assessment](#docs-m01). Updating the README in the same change means before landing, not at intermediate commits. Do not require routine README maintenance during implementation or before each commit. Explicit README authoring and review requests remain available independently. Keep other affected guidance subject to this procedure.

For substantive README authoring or restructuring, use the local [repository guidance criteria](#docs-m02). Apply the [clear findings guidance](#write-clear-findings), [shared review conditions](#shared-review-conditions) and [documentation review methods](#docs-m03).

<a id="shared-review-conditions"></a>
### Shared review conditions

Use these conditions within the task's scope. A routine typo correction does not require a full documentation audit.

Keep assessment requests read-only. If a helper is unavailable, disclose that limit and apply the available criteria directly.
If required validation cannot run, leave it unverified. Do not install helpers automatically.

Minor factual corrections and routine typo fixes need focused review of the affected passage and dependencies, not the full authoring workflow or an audit. For material workflow changes, assess representative scenarios with evidence proportionate to the changed decisions. Reuse existing records and tooling. The [review methods](#docs-m03) explain task-specific assessment and evidence limits.

These conditions apply to both [DOCS-A01](#docs-a01) and [AGENT-A01](agent-instructions.md#agent-a01), including focused minor fixes, material workflow changes, unavailable helpers, evidence limits, and the active workflow's permissions.


## Repository documentation methods

<a id="docs-m01"></a>
<a id="assess-readme-during-shipping"></a>
### DOCS-M01. Assess README during shipping

Perform this assessment at shipping entry, after the active workflow's initial safety inspection and before the independent review and final checks that support landing. The assessment does not replace those controls or authorize a merge. Earlier development tests remain useful; they do not trigger README maintenance.

1. Compare the complete change being delivered with the README or established documentation entry point. For PR delivery, assess each PR's scope. Check affected capabilities, limitations, prerequisites, setup, usage and verification commands, entry points, and navigation against current evidence. Keep unrelated documentation cleanup outside scope.
2. If the change needs no documentation update, leave the entry point unchanged. Do not require a README where a maintained entry point already provides the relevant guidance.
3. Complete task-relevant corrections before landing, within the user's authorization. Use the [authoring guidance](#docs-m02) for substantive README work and focused review for minor corrections. If permission or evidence prevents a correction, report the affected gap through the existing shipping workflow. Do not silently expand scope or claim the gap is resolved.
4. If documentation changes after verification, apply the active shipping workflow's rules for fresh checks and review of the changed revision. Reuse unaffected runtime evidence only when that workflow's conditions permit it. Do not rely on a verdict for a revision it does not cover.

This is a shipping checkpoint, not a hook or a routine implementation or per-commit gate. Read-only assessments and work that is not being shipped do not trigger automatic README maintenance. Explicit README authoring and review requests retain their requested scope.

<a id="docs-m02"></a>
<a id="provide-repository-guidance"></a>
### DOCS-M02. Provide repository guidance

For substantive README creation or revision, apply the criteria below to supported reader tasks and current source evidence. For a targeted assessment, judge the existing content against applicable [DOCS-R02](../requirements/documentation.md#docs-r02), local requirements and those tasks. Keep assessment read-only and return findings, not replacement content. Minor corrections retain the focused scope in [DOCS-A01](#docs-a01).

For [DOCS-R02](../requirements/documentation.md#docs-r02), provide or link to the information needed to complete the supported task through the README or established entry point:

- Explain the repository's purpose, supported use, and relevant limitations.
- State the prerequisites, supported versions, configuration, and working directory before the commands that need them.
- Give the default setup, run, and verification sequence, or link to maintained instructions. State the expected outputs or observable results.
- Where useful, link to the architecture explanation, responsible owner, or maintained example.

Use relative links for internal documentation. Keep shared facts in one maintained source. Let the README orient readers and agent instructions direct agent execution. Select coverage for the repository's actual tasks rather than requiring fixed sections, a document inventory, or a README in every directory. Verification instructions have the more specific requirements in [VERIFY-R14](../requirements/verification.md#verify-r14) and [VERIFY-R15](../requirements/verification.md#verify-r15).

<a id="review-documentation-and-agent-instructions"></a>
<a id="docs-m03"></a>
<a id="verify-guidance"></a>
### DOCS-M03. Verify guidance

For a broad repository assessment, `audit-codebase` retains scope, standards interpretation, prioritisation, and the combined report. Use the relevant documentation or [agent instruction specialists](agent-instructions.md#agent-m01) for bounded questions within that scope. Pass the target, governing requirements or accepted outcomes, evidence question, and read-only boundary. Return their findings to the assessment lead for classification and consolidation. Helper reuse adds no separate review round or permission to repair findings.

Distinguish an artifact defect from contributor-process evidence. Incorrect setup instructions or a contradictory skill handoff can establish a defect under an applicable requirement. Missing evidence that an author invoked a helper does not prove that the procedure was skipped or that the artifact is defective. Observed failure to follow an applicable required procedure is a process finding. Invocation alone does not establish conformance. Do not require historical records the procedure did not require.

For [DOCS-R01](../requirements/documentation.md#docs-r01), follow the guidance a reader uses to find a supported implementation. Compare referenced patterns and examples with current supported paths. Check whether superseded examples are removed or clearly identified within scope. Finding one correct example does not establish that another advertised path is current.

Start with the user's accepted outcome or an independent governing source, not expected results inferred solely from the wording under review. Check factual claims against the source or observed behaviour that supports them. Compare a prior version or baseline before claiming an improvement.

Choose evidence for the uncertainty introduced by the change:

| Evidence | What it can establish | Limit |
|---|---|---|
| Mechanical checks with existing tools | Links, references, identifiers, or syntax meet the rules the tools check. | Valid structure does not establish accurate meaning or usable instructions. |
| Semantic review or a scenario walkthrough | A reviewer can trace the supported task, decisions, prerequisites, and handoffs against accepted outcomes. | A walkthrough does not establish observed agent behaviour. |
| A bounded agent exercise | The observed agent followed the selected scenario under the recorded inputs and conditions. | One run does not establish general reliability across agents, inputs, or workflows. |

For a material documentation workflow change, select realistic scenarios for the changed decisions, including a relevant condition, failure, or handoff. Use the [agent scenario method](agent-instructions.md#agent-m02) when agent execution is the uncertainty. No fixed scenario count, live evaluation for every edit, permanent evaluation infrastructure, metadata template, or new CI gate is required.

Report evidence and limits under [VERIFY-A11](verification.md#verify-a11) and retain evidence in the existing record under [VERIFY-A12](verification.md#verify-a12). Apply [VERIFY-R04](../requirements/verification.md#verify-r04) and [VERIFY-R05](../requirements/verification.md#verify-r05) when choosing what a check can claim and how its expected result is justified.

<a id="write-clear-findings"></a>
### Write clear findings

Lead with what should change, where, and why it matters. Name the affected operation and the
consequence instead of a vague quality label. Use the repository's actual names and consistent
terms. Prefer direct sentences, concrete examples, and one meaningful point per paragraph.

Keep the governing requirement, source evidence and material uncertainty beside the conclusion.
Separate accepted intent, observed behavior and recommendations. Explain what a command proves
and what it leaves unverified. Remove repeated qualifications, unsupported praise and filler.
Scale the format to the question rather than forcing a template or a fixed number of findings.
