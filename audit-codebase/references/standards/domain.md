# Domain operations, valid values, and authorization

Apply within adopted or instructed scope; see [governance](../governance.md).

## Requirements

<a id="domain-r01"></a>
### DOMAIN-R01. Complete operation ownership and shared entry points
Each important business operation owns its rules, required validation, state transitions, and coordinated updates. Entry points for the same operation call its owning implementation, with no caller-assembled steps or superseded bypasses within authorised scope.

<a id="domain-r04"></a>
### DOMAIN-R04. Explicit domain distinctions and states
Where practical and protective, representations make domain distinctions and valid state combinations explicit. Model distinct states that carry state-specific fields or rules as discriminated (tagged) unions with exhaustive handling rather than flat optional-field or boolean-flag bags (such as `{ status, isLoading, data?, error? }`) that allow impossible combinations to compile. Where supported type, visibility, or call checks can reliably protect a consequential distinction or validation boundary, they enforce it while permitting legitimate trusted construction.

<a id="domain-r05"></a>
### DOMAIN-R05. External input and configuration validation
Validate external data at the point of receipt where validation protects an operation's rules—and unconditionally for external inputs and configuration in new-repo production or promoted code.

<a id="domain-r06"></a>
### DOMAIN-R06. Invariant preservation after construction
Where mutating a value could break a correctness invariant, the representation or supported update operation preserves that invariant.

<a id="domain-r08"></a>
### DOMAIN-R08. Entry-point authorization and tenant isolation
Every external or cross-tenant entry point enforces authentication, authorization, and resource or account ownership fail-closed against current state before executing or returning protected operations; well-formed input shape never substitutes for permission.

## Key mechanisms and assessment checks

- **Operation ownership & bypasses (`DOMAIN-R01`):** Routes, workers, and CLI commands call one complete operation (not a helper whose callers sequence steps). Pass only the needed operation capability (e.g., a submission callable rather than a raw store with `save()`). Remove duplicate paths within scope and exercise affected entry points ([VERIFY-A04](verification.md#verify-a04)).
- **Authorization & tenant boundaries (`DOMAIN-R08`):** Verify authn/authz and tenant/account ownership checks on every external entry point (HTTP routes, RPC handlers, batch imports, admin commands, background jobs handling user-supplied IDs). Confirm default-deny on missing/expired credentials or mismatched tenant IDs; test both authorized and unauthorized/cross-tenant cases ([VERIFY-A03](verification.md#verify-a03)).
- **Discriminated unions & exhaustive state handling (`DOMAIN-R04`):** Replace flat optional-field and boolean-flag bags (`{ status, isLoading, data?, error? }`) with tagged unions when variants carry distinct fields or invariants, and enforce exhaustive handling:
  - **TypeScript:** Literal `kind` discriminant field with `switch` checked by `@typescript-eslint/switch-exhaustiveness-check` or an explicit `never` default check.
  - **Python:** `Literal`-tagged dataclasses (or Pydantic `Field(discriminator=...)` unions at external boundaries) handled via `match` with `typing.assert_never(...)` under `mypy --strict`.
  - **Wire schemas (OpenAPI / JSON Schema):** `oneOf` paired with `discriminator` so boundary validators and generated clients reject mixed-state payloads.
- **Representations and their limits:**

| Need | Mechanism | Limit to verify |
|---|---|---|
| Distinguish IDs with same shape | `NewType` (Python) or branded type (TS) | Static only—does not parse input or prove existence/permission. |
| Group internal values | Typed dataclass / record | Annotations alone do not validate runtime values. |
| State-specific fields | Discriminated (tagged) union of state variants with exhaustive handling | Shape alone does not prove a transition is currently permitted. |
| Local value invariant | Validated constructor + restricted mutation | Shallow immutability does not protect nested mutable collections. |
| Unknown external data | Boundary runtime validator (e.g., Pydantic) | Does not prove business eligibility or authorization; watch bypass constructors (`model_construct`). |

- **State & input pitfalls to check:**
  - Separate receipt validation (shape, range, units) from authorization (`DOMAIN-R08`) and write-time eligibility against current persistent state ([DATA-R04](data.md#data-r04))—a well-formed ID can still name another account's record.
  - Check every external entry point (HTTP, CLI, batch imports, config, provider responses); a validated HTTP model proves nothing about an import command.
  - Connect any alleged `DOMAIN-R06` violation to a permitted/supported mutation path—mutable fields alone are not a `DOMAIN-R06` violation if supported operations preserve the invariant, though direct cross-boundary internal field access flagged by `deslop-please` (`field-leak`) still warrants encapsulation behind owning operations ([DESIGN-R02](design.md#design-r02), `DOMAIN-R04`).
  - Never invent undocumented ranges or transition rules; report unclear completion promises or contracts explicitly.
