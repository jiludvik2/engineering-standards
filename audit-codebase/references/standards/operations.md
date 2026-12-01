# Runtime operation and observability

Apply within adopted or instructed scope; see [governance](../governance.md).

## Requirements

<a id="ops-r01"></a>
### OPS-R01. Useful and safe diagnostics
Failures expose diagnostics that identify the problem and provide enough context to locate its cause without disclosing secrets.

<a id="ops-r02"></a>
### OPS-R02. Unattended production failure detection and response
Where unattended production work has consequential effects when missed, stalled, or failed, define expected outcomes or freshness. Proportionate detection notifies a responsible person or automated responder in time, and response/recovery outcomes are observable. A live process or unread error logs alone do not satisfy this.

<a id="ops-r03"></a>
### OPS-R03. Documented requirements to run and verify production *(new-repo production / promotion)*
Document the setup and operational requirements needed to run and verify the production application (maintain via [DOCS-A01](documentation.md#docs-a01) and [VERIFY-R14..R15](verification.md#verify-r14)).

## Key mechanisms and assessment checks

- **Safe diagnostics (`OPS-R01`):** Trace actual error responses, logs, and command outputs (including nested/upstream errors) for both actionable context (operation, cause, correlation) and secret leakage. For permitted probes, use harmless synthetic secrets—never real credentials. Prefer identifiers over dumping full payloads.
- **Unattended failure detection (`OPS-R02`):**
  - Check whether a healthy process can conceal a missed run, stale output, or stalled worker—measure the promised outcome/freshness, not just process liveness.
  - Check common-mode failure: a freshness checker running inside the same failed scheduler cannot detect that scheduler's absence.
  - Compare total detection + response + recovery time against the accepted deadline; ensure automatic retries preserve [DATA-R08..R11](data.md#data-r08) and [COMM-R01](communication.md#comm-r01).
  - Read-only assessments never inject faults or trigger notifications against production; a configured destination alone does not prove delivery.
- **Built / installed artifact verification:** Where packaging or deployment changes execution, test the actual built or installed artifact outside the source checkout to catch missing runtime files, undeclared dependencies, or broken entry points. Checkout-only tests and build success alone do not establish the installed workflow.
