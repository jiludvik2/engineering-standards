# Agent instructions

Use the [single task selector](../select-relevant-standards.md#find-guidance-for-the-task) to select the applicable requirements, actions, and methods. Read [practice applicability](../select-relevant-standards.md#practice-applicability) with each selected action. Methods explain mechanisms and evidence limits without adding independent requirements.

## Agent instructions actions

### Change agent instructions

<a id="agent-a01"></a>
#### AGENT-A01. Update and review affected agent instructions

When changing agent instructions or their supported usage, review the affected instructions and required references for accuracy, coverage, clarity, order, consistency, and handoffs. Update affected guidance in the same change when capabilities, entry points, prerequisites, commands, or supported behaviour change.

For skill creation, updates, or reviews, apply the local [instruction review criteria](#agent-m01) alongside the bundled [skill review criteria](../skill-review.md) (and available platform-native authoring guidance when appropriate), and check package structure separately with tools appropriate to the target platform. Apply the [clear findings guidance](documentation.md#write-clear-findings), [shared review conditions](documentation.md#shared-review-conditions) and [agent review methods](#agent-m02). A related README update follows [DOCS-A01](documentation.md#docs-a01), including its shipping timing.


## Agent instructions methods

<a id="agent-m01"></a>
<a id="write-usable-agent-instructions"></a>
### AGENT-M01. Write usable agent instructions

For skills and their workflow resources, apply the bundled [skill review criteria](../skill-review.md) (including its source-ownership, installed-link, vendor-copy, and validator side-effect checks) and review these questions within the selected scope:

- Does the name and description select the intended request and distinguish relevant near misses?
- Are required inputs obtainable before use, and do unavailable inputs leave dependent work explicit?
- Are prerequisites, action order, conditions and exceptions clear without prescribing unnecessary steps?
- Are read-only review, authorized editing, installation and publication permissions kept distinct?
- Do references resolve, retain material conditions and provide enough context without private history?
- At a handoff, are the recipient, accepted outcome, evidence, limits and next responsibility clear?

Assess against applicable [AGENT-R01](../requirements/agent-instructions.md#agent-r01), local rules and
accepted outcomes. Preserve supported platform metadata and invocation policy. Check required metadata,
package files and references with the target platform's available validator where applicable. Do not
infer behavioral reliability from structural validity. Report unavailable validation without installing
tools automatically. A review does not authorize scaffolding, metadata generation, repairs or installation.

For other agent instructions and playbooks, use [AGENT-R01](../requirements/agent-instructions.md#agent-r01) to review the supported path. Make clear which actor follows an instruction, when it applies, what action to take, and which order or dependency matters. Identify required inputs, permitted actions, material decisions, outputs, and completion conditions. At a handoff, identify the recipient, necessary context, and next responsibility.

Give the agent the accepted requirements and context needed for its task without relying on unavailable conversation history. Put prerequisites before dependent actions. Distinguish required, conditional, and optional work. Resolve contradictions through explicit conditions or precedence. Link conditional detail where its condition arises. Read the references needed for the selected path rather than recursively loading every linked resource. Preserve the active workflow's permissions and delivery decisions.

<a id="agent-m02"></a>
### AGENT-M02. Verify agent guidance

Use the shared [guidance review and evidence distinctions](documentation.md#docs-m03), including read-only specialist handoffs, source-supported expectations, and limits on mechanical, semantic, and observed evidence.

For a material workflow change, select realistic scenarios for the changed decisions, including a relevant condition, failure, or handoff. Use a bounded agent exercise only when consequential uncertainty remains and the exercise is authorised. Invoking a skill alone does not prove that its instructions worked. No fixed scenario count, live evaluation for every edit, permanent evaluation infrastructure, metadata template, or new CI gate is required.

Report evidence and limits under [VERIFY-A11](verification.md#verify-a11) and retain evidence in the existing record under [VERIFY-A12](verification.md#verify-a12). Apply [VERIFY-R04](../requirements/verification.md#verify-r04) and [VERIFY-R05](../requirements/verification.md#verify-r05) when choosing what a check can claim and how its expected result is justified.
