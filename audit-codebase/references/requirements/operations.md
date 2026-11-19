# Runtime operation and observability requirements

Select applicable groups through the [standards selector](../select-relevant-standards.md). Apply its [applicability and reference types](../select-relevant-standards.md#applicability). Section conditions remain part of each requirement when cited alone.

## Runtime diagnostics and detection

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-047"></a>
<a id="ops-r01"></a>
### OPS-R01. Useful and safe diagnostics

Failures expose diagnostics that identify the problem and provide enough context to locate its cause without disclosing secrets.

Enforcement and verification: [Diagnostic assessment, OPS-M02](../actions-and-methods/operations.md#ops-m02).

<a id="cs-072"></a>
<a id="ops-r02"></a>
### OPS-R02. Unattended production failure detection and response

Where production work runs unattended and missed, stalled, or failed work has consequential effects, expected outcomes or freshness are defined.

Proportionate detection makes these failures known to a responsible person or automated responder in time to meet the accepted need. Response actions and recovery completion or failure are observable. A live process or unread error logs alone do not establish this outcome.

Enforcement and verification: [Failure detection and response, OPS-M03](../actions-and-methods/operations.md#ops-m03), [Detection and response assessment, OPS-M04](../actions-and-methods/operations.md#ops-m04).


<a id="prepare-production-code-in-a-new-repository"></a>
## Production operational guidance

Selected production requirements apply to production code in new repositories and before a new spike repository is promoted to production, under the accepted transition. Each requirement retains its language and interface conditions.

For production code in any language, apply [VERIFY-R07](verification.md#verify-r07) for the same pinned local and CI checks and documented commands.

<a id="dd-027"></a>
<a id="ops-r03"></a>
### OPS-R03. Documented requirements to run and verify production

The setup and operational requirements needed to run and verify the production application are documented.

Enforcement and verification: [Operational guidance, DOCS-M02](../actions-and-methods/documentation.md#docs-m02), [Verification instructions, VERIFY-M07](../actions-and-methods/verification.md#verify-m07).

Required actions, when triggered: [Maintain affected guidance, DOCS-A01](../actions-and-methods/documentation.md#docs-a01).
