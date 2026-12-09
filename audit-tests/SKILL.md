---
name: audit-tests
description: >-
  Audit tests for a code change, feature, subsystem, or bounded suite across any language or test
  runner. Use when the user wants to assess behavioral coverage, assertion strength, test execution,
  reliability, or prune and consolidate low-value tests (includes deep stack guidance for Python,
  React, and Next.js). Reports evidence-backed findings and limitations; changes tests only when
  explicitly requested. Do not use for ordinary test writing, debugging one failure, security
  review, or feature implementation.
---

# Audit tests

Assess whether tests in a bounded scope provide credible evidence for intended behavior. Return a
small set of material, actionable findings; never optimize for test count, coverage percentage, or
deletion volume, and never claim a suite is safe or complete.

Default operation is **read-only**. An explicit request to prune tests or fix supported findings
authorizes only the affected test and test-support cleanup plus proportionate verification—not
unrelated restructuring, new infrastructure, or production behavior changes.

## 1. Bound scope, objective, and behavior

- **Scope shape:** **Change** (diff/commit range/working changes), **Feature or subsystem** (one
  named behavior and its boundaries), or **Suite** (one bounded directory, package, or CI job). Use
  what the user names; otherwise pick the current change or smallest reasonable target. Never expand
  silently into a repository-wide campaign.
- **Objective (optional, combinable):** *Coverage & assertion strength*, *Test value & pruning*
  (load [pruning guidance](references/junk-test-patterns.md#prune-coherent-groups) to cut coherent
  test+fixture groups together), or *Reliability & speed*; otherwise run a balanced audit. State
  unassessed dimensions explicitly, and never recommend deletion without verifying retained distinct
  failure detection.
- **Intended behavior:** Derive observable outcomes and failure paths from requirements, accepted
  contracts/designs, docs, and user instructions—not solely from code or existing tests. When
  governing sources conflict or leave behavior unsettled, report a `suspected gap` or unassessed
  property without inventing requirements.
- **Execution profiles** (classify applicable test groups when material):
  - `local-hermetic`: local, no external network or shared services;
  - `local-service`: local, needs managed browser, container, DB, or queue;
  - `external-network`: remote service, credentials, quotas, mutable remote data, or charges.
  Mark `slow` separately from observed timings/config/CI placement (never infer from test level) and
  note the expected lane (local, PR CI, scheduled, release).
- **Stack and runner guidance:** Apply the seven-step causal trace below and
  [junk-test patterns](references/junk-test-patterns.md) across any language or runner (Python,
  TypeScript/Node, Rust, Go, frontend, CLI) through existing repository tooling. Load stack
  add-ons only when those technologies appear in scope:
  - [Python](references/python.md) for pytest/unittest, fixtures, patching, DBs, or async code.
  - [React and Next.js](references/react-nextjs.md) for component, browser, route, action,
    middleware, rendering, caching, auth, or hydration behavior.
  For cross-stack backend + frontend flows, check that both sides prove the same request, response,
  serialization, status, and error contract (independently passing mocks do not prove integration).

## 2. Trace credible proof and execute proportionately

For each important behavior, trace `test input -> exercised production path -> relevant boundary -> assertion`:

1. What intended observable behavior or invariant does the test protect?
2. What plausible defect should make it fail?
3. Does the test exercise the path and boundary needed to detect that defect?
4. Do assertions distinguish success from that plausible failure?
5. Does existing evidence already protect the same risk at a stronger boundary?
6. Is the oracle independent of the implementation under test?
7. For negative cases, does execution actually reach and fail at the claimed boundary?

Tests at different levels are not duplicates when they catch distinct failure modes. For balanced or
value/assertion/duplication audits (or whenever a suspect pattern appears), read
[junk-test patterns](references/junk-test-patterns.md) and evaluate each candidate at the smallest
unit (test, assertion, fixture, mock, seam) against its retention rules. Flag test seams only when
they leak internals, alter production behavior, or let tests bypass the claimed path. For claimed
regression tests, check available history/repro without requiring mutation testing or inferring
uselessness from missing history.

**Execution rules:** Inspect source, config, collection, exclusions, and retained results first,
then run the cheapest focused command that resolves material uncertainty (`local-hermetic`
automatically; inspect setup/shared-data effects before `local-service`). Before running any
`external-network` or `slow` group without an existing user/repo policy, offer one choice: run all
applicable groups within disclosed bounds, ask per command, or skip and report limits (in unattended
work with no policy, skip and report—never treat skips as failures). Never install tools, add
coverage gates, edit runner config, or run mutation/source-deletion probes during the audit.

## 3. Report findings

Write concisely in clear, concrete prose. Rank items strictly by real-world impact first (effort
second as ROI context), explain each finding in plain English without cryptic shorthand or
duplicate summary tables, and omit empty sections or test-count inventories:

- **Two-tier output (`audit-report.md` + clean chat report):** For multi-file or suite-level audits
  when the host runtime supports persistent conversation artifacts outside the target repository,
  save the **full human-readable report plus a raw Evidence Appendix** (executed test commands,
  per-test causal traces, retained-protection inventory, execution-profile matrix, and unassessed
  files/exclusions) to `audit-report.md` and link it at the top of the opening section. In CLI or
  runtimes without conversation artifacts (or small focused audits), present the clean report
  directly in chat without creating repository files, and emit raw traces on request.

Present the chat report in this impact-first structure:

1. **Verdict (2 to 3 lines):** State the audited scope, objective, link to `audit-report.md` (when
   saved), what existing tests credibly protect today, and the top gap or decision.
2. **Test gaps and recommended changes (sorted highest Impact first):** Give each item a short ID
   (`T1`, `T2`, ...), `Impact · Effort` cue (`High`: important behavior can regress unguarded or
   tests fail to run/exercise the claimed path; `Medium`: meaningful boundary, assertion, or
   reliability weakness; `Low`: localized fragility), and status (`Confirmed problem` vs. `Suspected
   gap`) with three plain-English beats:
   - **Today:** Concrete unguarded, mocked, brittle, or duplicated test boundary (noting execution
     profile when material).
   - **Impact:** Plausible production failure that can slip through undetected, or concrete
     maintenance/flakiness drag, and how it triggers.
   - **Change:** Concrete addition, assertion fix, or coherent test+fixture pruning group, explicitly
     naming the **distinct failure detection preserved** and ending with a quiet file link.
3. **Decisions needing a call (sorted highest Impact first, omit when none):** Only genuine suite or
   cost trade-offs (such as pruning a slow overlapping suite, `external-network`/`slow` CI lane
   placement, or adding a `local-service` harness), presented with **Situation -> Impact &
   trade-off -> Options table (`Option | What changes | Risk / impact reduced | Ongoing cost /
   risk`) -> Why recommended**.
4. **Retentions and caveats (compact bullets):** Material tests kept intentionally (naming their
   distinct failure protection) and inspected-only vs. executed vs. unassessed scope (including
   execution profiles and `external-network`/`slow` policy limits, distinguishing retained results
   from fresh runs).
5. **Closing prompt (1 line):** Ask which item IDs and options to act on without modifying files
   unless requested.

`No material findings in the inspected scope` is valid (not a completeness claim). When returning
results to a broader `audit-codebase` owner, map a `Confirmed problem` in test coverage or
credibility to `Violation` (when an adopted `VERIFY`, `SETUP`, `PY`, or `REACT` obligation is unmet)
or `Verification gap` / `Proposal` (under an unadopted lens), map a `Suspected gap` to `Verification
gap`, map pure maintenance or pruning improvements to `Proposal`, and map an unguarded production
bug to `Violation` (when breaking an in-scope standard) or to an incidental `Defect` (only when
outside in-scope standards). Return both the concise findings and raw causal traces so the owner can
populate `audit-report.md`, and hand approved changes to the recipient's active workflow or lead (or
return to the broader assessment owner when delegated).

## 4. Apply authorized fixes (only when explicitly requested)

Change only what resolves supported findings while preserving governing behavior and running focused
checks plus affected suites/static checks. Apply
[pruning guidance](references/junk-test-patterns.md#prune-coherent-groups) before deleting; remove
newly unused fixtures, helpers, and imports after checking other users; report obsolete production
wrappers/hooks unless production refactoring is in scope. Never weaken assertions, bypass production
paths, or delete pre-existing failing tests without diagnosis. Report what was removed/consolidated,
retained coverage, and executed checks (a green suite after deletion does not prove removed coverage
was redundant).

**Completion:** Done when target, objective, collection/CI wiring, execution profiles, traced
behavior vs. assertions, junk-pattern retention checks, executed commands, and remaining limits are
explicit (completion means the audit finished, not that every weakness is fixed).
