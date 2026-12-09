# Design and enforceable boundaries

Apply within adopted or instructed scope; see [governance](../governance.md).

## Requirements

<a id="design-r01"></a>
### DESIGN-R01. Restrictions distinguish delegation from bypass
Where an import or call restriction protects a boundary, it permits legitimate delegation through the owning operation and distinguishes it from the prohibited bypass.

<a id="design-r02"></a>
### DESIGN-R02. Executable protection for enforceable rules
Where code or an automated check can reliably enforce an adopted rule within authorised scope, that protection exists—instructions alone do not satisfy it. Covers reliably enforceable constraints on module interfaces, implementation-detail access, dependency direction, and concrete dependency construction.

## Triggered actions

<a id="design-a01"></a>
### DESIGN-A01. Assess recurring mistake classes
When review reveals a recurring mistake, assess during review or post-fix reflection whether ownership, interfaces, types, or automated checks can prevent its class.

<a id="design-a02"></a>
### DESIGN-A02. Compare consequential structural alternatives
When proposing a consequential change to module responsibilities, interfaces, or dependencies, compare the strongest feasible alternative (including retaining the current design). State the concrete caller or maintenance burden addressed, contracts and distinct test protections to preserve, and decisive tradeoff in the proposal or existing task record.

<a id="design-a03"></a>
### DESIGN-A03. Enforce affected architecture constraints
When changing module responsibilities, public interfaces, dependency directions, or concrete dependency construction, inspect existing enforcement and close reliably enforceable gaps within authorised scope (demonstrating a rejected bypass and valid control per [VERIFY-A03](verification.md#verify-a03)). Adding a new tool or changing required checking policy still needs requested adoption.

## Key mechanisms and assessment checks

- **Safeguard hierarchy (preference, not a mandatory sequence):** Prefer ownership and narrow interfaces that eliminate invalid paths, then types/invariants, then automated checks; keep prose for remaining judgment. Choose the smallest safeguard that meets the need, and decline any lint whose noise outweighs its protection.
- **Architectural linting (`deslop-please`):** Use `deslop-please` (see [automated checkers](../select-relevant-standards.md#automated-checkers)) as a static structural check for `DESIGN-R02` / `DESIGN-A03`. Treat coupling diagnostics (`module-cycle`, `tangle`, `field-leak`) as hard structural defects and size/shape heuristics (`long-file`, `wide-directory`, `shallow-module`) as cohesion signals to fix from first principles (deep modules, narrow interfaces, clean layering, real encapsulation) rather than mechanical line-splitting or artificial wrappers. Baseline pre-existing legacy debt or justified cohesive exceptions only via a reviewed `--allow <path>` file ([VERIFY-R03](verification.md#verify-r03), [VERIFY-A07](verification.md#verify-a07)). Limits: `deslop-please` checks static module/field structure and size heuristics—not semantic operation ownership (`DOMAIN-R01`), runtime invariants, or inactive Rust `cfg` code unless checked with matching `--target`/`--features`.
- **Repo-specific boundary rules (`DESIGN-R01`, `DESIGN-R02`):** When a project needs concrete import or API restrictions beyond `deslop-please`, prefer existing linter rules (ESLint `no-restricted-imports` and `no-restricted-syntax`, Ruff `TID251`) or declarative `ast-grep` rules over custom one-off checker scripts ([SETUP-A06](setup.md#setup-a06)). Write diagnostics that name the canonical replacement, and verify the rule allows legitimate delegation (`DESIGN-R01`).
- **Periodic dead-code sensors:** Complement `deslop-please` during audits or maintenance passes with `knip` (unused TypeScript/JavaScript files, dependencies, and exports) and `vulture` (unused Python code). Verify dynamic entry points, framework hooks, and CLI targets before deleting flagged code or baselining.
- **Interface & consolidation judgment:** Judge a module by what callers must understand (ordering, invariants, errors, config, resources) alongside `deslop-please` cohesion signals. Remove shallow indirection that owns no useful work; preserve encapsulation where callers would otherwise reconstruct that work or access internal fields (`field-leak`). Consolidate in-process modules only when they serve one domain responsibility and reduce caller burden without blurring distinct lifecycles, security obligations, or creating oversized god-files or wide sibling sprawl. Name actual responsibilities rather than generic "service"/"component" labels. Weight deepening and refactoring proposals toward active churn hotspots (`git log`); leave stable, rarely changed modules alone unless they carry an active defect or security risk.
- **Dependency binding:** Construct concrete dependencies in an identifiable setup function and pass narrow typed interfaces or callables (`Protocol` or `Callable` in Python) defined near the consumer—do not invent ports, layers, or DI frameworks solely for tests.
- **Boundary enforcement limits:**
  - Visibility/export controls, `deslop-please`, and import checks catch static module/field structure, not methods exposed on an already-injected object or external processes writing directly to storage.
  - Cover external dependencies and cross-feature rules explicitly; classify existing modules before enabling exhaustive layer rules.
  - A text match that rejects both bypass and delegation fails `DESIGN-R01`; verify with both a forbidden case and a valid control.
- Adapted caller-knowledge and consolidation guidance retains [attribution and license](../../THIRD-PARTY-NOTICES.md).
