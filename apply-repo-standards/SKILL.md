---
name: apply-repo-standards
description: >-
  Apply repository-selected standards during implementation, refactoring, verification or review.
  Use when repository instructions invoke this skill or the user asks to apply standards within
  an existing task. Select relevant obligations and guidance, carry them into delegated work,
  and check the affected outcomes. Does not adopt standards, run a general assessment, or replace
  the active execution workflow.
---

# Apply repository standards

Keep adopted standards connected to the actual change from preparation through implementation and
review. The active execution lead retains planning, delegation, permissions, and delivery; this
skill adds no second coordinator, report, or tracker.

## 1. Resolve governing sources

Read repository `AGENTS.md`, referenced policy, accepted requirements/ADRs, and explicit task
instructions to identify selected standards, source revision, component scope, exceptions, and
transitions. An explicit instruction to follow a standard remains binding even if revision metadata
is incomplete.

For the bundled library, locate
[select-relevant-standards.md](../audit-codebase/references/select-relevant-standards.md) and
resolve the adopted revision before relying on it (never replace an unavailable adopted source with
installed latest; leave only dependent conclusions unverified and continue independent work). When
no shared standards are adopted, follow existing repository rules without adopting the library or
inferring a toolchain; descriptive methods may still inform design choices as non-binding advice.

## 2. Select and apply guidance to the change

Use the governing source's task lookup and applicability to select relevant requirements, triggered
contributor actions, and design/verification methods for affected components (revisiting selection
if scope expands). Read full clauses and conditions, not just IDs, and honor assessment exclusions
and archived-code execution prohibitions (including through active callers).

Keep read-only reviews and preparation read-only even when linked actions describe implementation.
Preserve existing required checks, framework, language, and tools; this skill grants no permission
to change policy, add gates, install tools, or repair unrelated findings. When domain meaning,
requirements, or architectural contracts remain unsettled, identify the unresolved decision,
accepted sources, and responsible decision-maker through the recipient's workflow rather than
inventing a rule.

## 3. Carry obligations into delegates

Pass delegates the governing source revision or resolvable references, relevant provisions, scope,
exclusions, behavior to preserve, required checks, and evidence limits—loading only relevant
clauses rather than copying the whole library. Use the active workflow's existing task record to
preserve continuity; do not duplicate its checkpoint or planning procedure.

## 4. Check affected outcomes

Verify the actual change against applicable obligations through real callers, configuration, and
required verification (including consequential bypasses/failure modes). A passing command alone
does not prove its claim, and a focused probe never replaces an unconditional required gate. Keep
unmet obligations, exceptions, and evidence limits visible in the existing review/record, and
distinguish bounded repairs from new adoption proposals. Return control to the active lead without
declaring the enclosing parent objective complete solely because local checks succeeded.
