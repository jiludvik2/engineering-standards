# Component communication requirements

Select applicable groups through the [standards selector](../select-relevant-standards.md). Apply its [applicability and reference types](../select-relevant-standards.md#applicability). Section conditions remain part of each requirement when cited alone.

## Retries and duplicate handling

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-025"></a>
<a id="comm-r01"></a>
### COMM-R01. Uncertain external outcomes

If a provider may have accepted an external effect before a timeout, the outcome remains marked uncertain until resolved. Another attempt proceeds only under one of two conditions. Either authoritative resolution establishes that the attempt cannot duplicate the effect, or an established provider contract guarantees safe replay of the same intent. Replay may itself recover the result. If neither path is supported, the operation follows its defined recovery behaviour.

Enforcement and verification: [Retry mechanisms, DATA-M01](../actions-and-methods/data.md#data-m01), [Retry and uncertain-effect assessment, DATA-M03](../actions-and-methods/data.md#data-m03).


## Communication contracts

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-068"></a>
<a id="communication-contracts"></a>
<a id="comm-r02"></a>
### COMM-R02. Explicit communication semantics

Consequential interactions between components have an explicit accepted contract for inputs, outcomes, and failures. Participating implementations honour that contract. Where acceptance and business completion are separate, the contract distinguishes them and defines how the outcome becomes known. Relevant timing, delivery, and recovery guarantees are explicit rather than inferred from a successful call or acknowledgement.

Enforcement and verification: [Contract meaning, COMM-M02](../actions-and-methods/communication.md#comm-m02), [Synchronous outcomes, COMM-M03](../actions-and-methods/communication.md#comm-m03), [Asynchronous completion, COMM-M04](../actions-and-methods/communication.md#comm-m04), [Contract assessment, COMM-M09](../actions-and-methods/communication.md#comm-m09).

<a id="cs-069"></a>
<a id="comm-r03"></a>
### COMM-R03. Supported communication compatibility

Communication contracts and participating implementations remain compatible across their supported producer and consumer versions, in representation and meaning. Where supported operation includes mixed versions, retained messages, rollout, or rollback, compatibility covers those conditions. Unsupported version combinations are identified. This requirement does not mandate permanent backward compatibility or mixed-version deployment.

Enforcement and verification: [Version compatibility, COMM-M07](../actions-and-methods/communication.md#comm-m07), [Contract assessment, COMM-M09](../actions-and-methods/communication.md#comm-m09).
