# Design and enforceable boundaries requirements

Select applicable groups through the [standards selector](../select-relevant-standards.md). Apply its [applicability and reference types](../select-relevant-standards.md#applicability). Section conditions remain part of each requirement when cited alone.

## Enforceable boundaries

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-065"></a>
<a id="design-r01"></a>
### DESIGN-R01. Restrictions distinguish delegation from bypass

Where an import or call restriction protects a boundary, it permits legitimate delegation and distinguishes it from the prohibited bypass.

Enforcement and verification: [Dependency restrictions, DESIGN-M02](../actions-and-methods/design.md#design-m02).

<a id="cs-058"></a>
<a id="design-r02"></a>
### DESIGN-R02. Executable protection for enforceable rules

Where code or an automated check can reliably enforce a rule within the authorised scope, that protection exists. Instructions alone do not satisfy this requirement. This includes reliably enforceable constraints on module interfaces, access to implementation details, dependency direction, and concrete dependency construction. Those constraints must follow from adopted repository standards or requirements accepted for the task.

Enforcement and verification: [Enforceability assessment, DESIGN-M04](../actions-and-methods/design.md#design-m04), [Dependency restrictions, DESIGN-M02](../actions-and-methods/design.md#design-m02).

Required actions, when triggered: [Enforce affected constraints, DESIGN-A03](../actions-and-methods/design.md#design-a03).
