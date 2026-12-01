# Domain operations and valid values

Apply within adopted or instructed scope; see [governance](../governance.md).

## Requirements

<a id="domain-r01"></a>
### DOMAIN-R01. Complete operation ownership
Each important business operation owns its rules, required validation, state transitions, and coordinated updates; callers do not assemble required steps themselves.

<a id="domain-r02"></a>
### DOMAIN-R02. Shared entry points
Where sharing protects an operation's rules, entry points for the same business operation call its owning implementation.

<a id="domain-r03"></a>
### DOMAIN-R03. No superseded paths that undermine rules
Within authorised scope, entry points have no superseded implementations or bypasses that undermine the operation's rules.

<a id="domain-r04"></a>
### DOMAIN-R04. Explicit domain distinctions and states
Where practical and protective, representations make domain distinctions and valid state combinations explicit. Where supported type, visibility, or call checks can reliably protect a consequential distinction or validation boundary, they enforce it while permitting legitimate trusted construction.

<a id="domain-r05"></a>
### DOMAIN-R05. External input validation
Where validation protects an operation's rules, validate external data at the point of receipt.

<a id="domain-r06"></a>
### DOMAIN-R06. Invariant preservation after construction
Where mutating a value could break a correctness invariant, the representation or supported update operation preserves that invariant.

<a id="domain-r07"></a>
### DOMAIN-R07. Production external-input and configuration validation *(new-repo production / promotion)*
Production code validates external inputs and configuration (broader than conditional `DOMAIN-R05`). Also apply [VERIFY-R07](verification.md#verify-r07) and [SETUP-A04](setup.md#setup-a04).

## Key mechanisms and assessment checks

- **Operation ownership & caller bypasses:** Routes, workers, and CLI commands call one complete operation (not a helper whose callers still sequence steps). Pass only the needed operation capability (e.g., a submission callable rather than a raw store with `save()`). Remove duplicate paths within scope; exercise affected entry points ([VERIFY-A04](verification.md#verify-a04)).
- **Representations and their limits:**

| Need | Mechanism | Limit to verify |
|---|---|---|
| Distinguish IDs with same shape | `NewType` (Python) or branded type (TS) | Static only—does not parse input or prove existence/permission. |
| Group internal values | Typed dataclass / record | Annotations alone do not validate runtime values. |
| State-specific fields | Union of state variants with exhaustive handling | Shape alone does not prove a transition is currently permitted. |
| Local value invariant | Validated constructor + restricted mutation | Shallow immutability does not protect nested mutable collections. |
| Unknown external data | Boundary runtime validator (e.g., Pydantic) | Does not prove business eligibility; watch validation-bypassing constructors (`model_construct`). |

- **State & input pitfalls to check:**
  - Separate receipt validation (shape, range, units) from write-time eligibility against current persistent state ([DATA-R04](data.md#data-r04))—a well-formed ID can still name another account's record.
  - Check every external entry point (HTTP, CLI, batch imports, config, provider responses); a validated HTTP model proves nothing about an import command.
  - Connect any alleged `DOMAIN-R06` violation to a permitted/supported mutation path—mutable fields alone are not a `DOMAIN-R06` violation if supported operations preserve the invariant, though direct cross-boundary internal field access flagged by `deslop-please` (`field-leak`, when installed) still warrants encapsulation behind owning operations (`DESIGN-R02`, `DOMAIN-R04`).
  - Never invent undocumented ranges or transition rules; report unclear completion promises or contracts explicitly.
