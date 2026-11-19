# Domain operations and valid values requirements

Select applicable groups through the [standards selector](../select-relevant-standards.md). Apply its [applicability and reference types](../select-relevant-standards.md#applicability). Section conditions remain part of each requirement when cited alone.

## Operation ownership

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-004"></a>
<a id="operation-ownership"></a>
<a id="standard-1-domain-rules-are-enforced-by-their-owning-operations"></a>
<a id="domain-r01"></a>
### DOMAIN-R01. Complete operation ownership

Each important business operation owns its rules, required validation, state transitions, and coordinated updates. Callers do not have to assemble the required steps themselves.

Enforcement and verification: [Operation ownership, DOMAIN-M01](../actions-and-methods/domain.md#domain-m01), [Ownership assessment, DOMAIN-M02](../actions-and-methods/domain.md#domain-m02).

<a id="cs-005"></a>
<a id="domain-r02"></a>
### DOMAIN-R02. Shared entry points

Where sharing protects an operation's rules, entry points for the same business operation call its owning implementation.

Enforcement and verification: [Operation ownership, DOMAIN-M01](../actions-and-methods/domain.md#domain-m01), [Ownership assessment, DOMAIN-M02](../actions-and-methods/domain.md#domain-m02).

<a id="cs-011"></a>
<a id="domain-r03"></a>
### DOMAIN-R03. No superseded paths that undermine rules

Within the authorised scope, entry points have no superseded implementations or bypasses that undermine the operation's rules.

Enforcement and verification: [Operation ownership, DOMAIN-M01](../actions-and-methods/domain.md#domain-m01), [Ownership assessment, DOMAIN-M02](../actions-and-methods/domain.md#domain-m02).


## Domain values and validation

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-007"></a>
<a id="domain-values-and-validation"></a>
<a id="domain-r04"></a>
### DOMAIN-R04. Explicit domain distinctions and states

Where practical and protective of an operation's rules, representations make domain distinctions and valid state combinations explicit. Where supported type, visibility, or call checks can reliably protect a consequential accepted distinction or validation boundary, they enforce that protection within the authorised scope. Legitimate trusted construction remains permitted.

Enforcement and verification: [Representations and invariants, DOMAIN-M03](../actions-and-methods/domain.md#domain-m03), [State and transition assessment, DOMAIN-M04](../actions-and-methods/domain.md#domain-m04).

<a id="cs-008"></a>
<a id="domain-r05"></a>
### DOMAIN-R05. External input validation

Where validation protects an operation's rules, the application validates external data at the point of receipt.

Enforcement and verification: [Representations and validation, DOMAIN-M03](../actions-and-methods/domain.md#domain-m03), [Input-validation assessment, DOMAIN-M05](../actions-and-methods/domain.md#domain-m05).

<a id="cs-019"></a>
<a id="domain-r06"></a>
### DOMAIN-R06. Invariant preservation after construction

Where a change to a value could break an invariant needed for correctness, the representation or supported update operation preserves that invariant.

Enforcement and verification: [Representations and invariants, DOMAIN-M03](../actions-and-methods/domain.md#domain-m03), [State and transition assessment, DOMAIN-M04](../actions-and-methods/domain.md#domain-m04).


<a id="prepare-production-code-in-a-new-repository"></a>
## Production input validation

Selected production requirements apply to production code in new repositories and before a new spike repository is promoted to production, under the accepted transition. Each requirement retains its language and interface conditions.

For production code in any language, apply [VERIFY-R07](verification.md#verify-r07) for the same pinned local and CI checks and documented commands.

<a id="dd-024"></a>
<a id="domain-r07"></a>
### DOMAIN-R07. Production external-input and configuration validation

Production code validates external inputs and configuration. This baseline is broader than the conditional operation protection in [DOMAIN-R05](#domain-r05).

Enforcement and verification: [Representations and validation, DOMAIN-M03](../actions-and-methods/domain.md#domain-m03), [Input-validation assessment, DOMAIN-M05](../actions-and-methods/domain.md#domain-m05).

Procedure: [Verify production failure cases and interfaces, SETUP-A04](../actions-and-methods/setup.md#setup-a04),
covering important failure cases and relevant API, persistence, and browser behaviour under its new-repository and promotion conditions.
