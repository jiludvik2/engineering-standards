# Component communication

Apply within adopted or instructed scope; see [governance](../governance.md).

## Requirements

<a id="comm-r01"></a>
### COMM-R01. Uncertain external outcomes
If a provider may have accepted an external effect before a timeout, keep the outcome marked uncertain until resolved. Another attempt proceeds only when authoritative resolution excludes duplication or an established provider contract guarantees safe replay of the same intent (which may recover the result). Otherwise follow the defined recovery path.

<a id="comm-r02"></a>
### COMM-R02. Explicit communication semantics
Consequential interactions between components have an explicit accepted contract for inputs, outcomes, and failures that participants honour. Where acceptance and business completion are separate, distinguish them and define how completion becomes known. State timing, delivery, and recovery guarantees explicitly rather than inferring them from a successful call or acknowledgement.

<a id="comm-r03"></a>
### COMM-R03. Supported communication compatibility
Contracts and implementations remain compatible in both representation and meaning across supported producer/consumer versions—including mixed-version rollout, retained messages, and rollback where supported. Identify unsupported version combinations. Does not mandate permanent backward compatibility or mixed-version deployment.

## Key mechanisms and assessment checks

- **Four distinct boundaries:** *Process* (independent crash / hidden transport outcome), *Trust* (validation & permissions at receipt per [DOMAIN-R05, R08](domain.md#domain-r05)), *Deployment* (mixed versions), *Delivery* (deferred handoff/retention/redelivery). Neither "async" nor a queue-shaped interface proves durability, ordering, or completion; ordinary in-process calls need no messaging protocol.
- **Synchronous calls:** Distinguish rejection before execution, completion, known failure, and uncertain outcome. Stopping a caller's wait on timeout does not prove remote cancellation or rollback. Compensation is a separate operation that can itself fail. Watch layered retries multiplying load and enforce explicit timeouts and backpressure ([OPS-R04](operations.md#ops-r04)).
- **Asynchronous delivery:** Distinguish *producer commit → publication → acceptance → processing → effect → consumer commit → acknowledgement → business completion*. Publication confirmation or broker acknowledgement does not prove business completion. Check crashes after effect but before acknowledgement (redelivery of completed work), poison-message quarantine visibility, and expiry mismatches between retained messages and duplicate-handling records ([DATA-R08](data.md#data-r08)).
- **Ordering, staleness, & evolution:** Concurrent consumers and redelivery break publication order—scope ordering (e.g., per account) and guard with version/sequence checks if needed. Schema compatibility alone does not guarantee semantic compatibility (e.g., changed currency unit, default, or error meaning).
- **Diagnostics & external limits:** Correlation IDs link traces ([OPS-R01](operations.md#ops-r01)) but do not provide duplicate protection. Adapter code and mocks cannot prove an unobserved external provider contract.

### Failure-to-evidence guide

| Possible failure | Evidence to select |
|---|---|
| Wrong HTTP validation, status, or wire shape | API test through real routing & serialization (e.g., HTTPX). |
| Provider differs from adapter assumptions | Permitted contract/integration check (mocks only test assumptions). |
| Synchronous timeout after committed effect | Interrupt response post-commit; inspect uncertain state & reconciliation/retry path. |
| Representation or meaning mismatch across versions | Run accepted examples through real encoder/decoder across supported rollout/rollback combinations. |
| Worker crash after effect, before acknowledgement | Exercise interruption + redelivery through relevant transport; inspect durable effects & dedup. |
| Broken browser-to-backend wiring | Selected Playwright journey against real local backend with state inspection. |
