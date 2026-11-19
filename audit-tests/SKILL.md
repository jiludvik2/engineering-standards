---
name: audit-tests
description: >-
  Audit tests for a code change, feature, subsystem, or bounded suite. Use when the user wants to
  assess behavioral coverage, assertion strength, test execution, reliability, or prune and consolidate
  low-value tests. Supports Python, React, and Next.js through repository tooling.
  Reports evidence-backed findings and limitations; changes tests only when explicitly requested. Do
  not use for ordinary test writing, debugging one failure, security review, or feature implementation.
---

# Audit tests

Assess whether the tests in a bounded scope provide credible evidence for the intended behavior. Return
a small set of material, actionable findings. Do not optimize for test count, coverage percentage, or
deletion volume, and do not claim that a suite is safe or complete.

The default operation is read-only. A request to prune tests or fix supported findings authorizes the
affected test and test-support cleanup, followed by proportionate verification. It does not authorize
unrelated suite restructuring, new infrastructure, or production behavior changes.

## Bound the audit

Use one of these scope shapes:

- **Change:** the requested diff, commit range, or current working changes and affected tests.
- **Feature or subsystem:** one named behavior and the implementation and test boundaries that support it.
- **Suite:** one bounded directory, package, or selected test job.

Use the scope the user names. If none is named, use the current change when one exists. Otherwise infer
the smallest reasonable target from the conversation and repository. Ask one focused question only when
choosing a target would materially change the audit. Never silently expand to a whole-repository campaign.

Resolve what the user wants to learn as well as which tests are in scope. An audit may emphasize, for
example:

- **Coverage and assertion strength:** which important behaviors lack credible proof;
- **Test value and pruning:** which tests, repeated scenarios, or supporting fixtures can be removed or
  consolidated while preserving meaningful behavioral protection; or
- **Reliability and speed:** which tests are unstable, poorly isolated, misplaced in the execution
  workflow, or unnecessarily slow.

These are optional and combinable objectives, not separate operations, fixed labels, or report sections.
Infer an objective from a clear request such as `find junk and duplicate tests`; do not ask the user to
choose a label. For pruning, actively seek a smaller maintainable suite, including groups of tests and
shared setup that can disappear together. Use the [pruning guidance](references/junk-test-patterns.md#prune-coherent-groups)
to choose concrete cuts rather than stopping at a list of smells. When no objective is stated, perform a
balanced audit of the bounded target.

A focused audit examines the evidence necessary for its objective and any adjacent evidence that could
materially change a finding. It need not complete every other audit dimension. State material dimensions
left unassessed, and do not make broader claims than the selected work supports. In particular, a value
audit does not establish complete behavioral coverage, and no audit may recommend deletion without
checking retained protection and distinct failure detection.

An audit can start when the repository is accessible and the target is identifiable. Missing authority
for intended behavior or unavailable execution limits the affected conclusions; it does not prevent
useful inspection of independent evidence.

## Establish the behavior and evidence boundary

Identify the observable outcomes, failure paths, and constraints needed to answer the audit question.
Use applicable requirements, accepted contracts and designs, repository documentation, and explicit
user instructions as authority within their scope. Code and tests show current behavior and assumptions;
they do not independently establish what the system should do.

When governing sources conflict or do not establish a material behavior, report a suspected gap or
unassessed property. Do not invent a requirement, call current behavior correct merely because a test
matches it, or turn an audit into requirements or design work.

Inspect the applicable implementation path, tests, runner configuration, fixtures, dependencies, and CI
jobs. Establish collection, exclusions, retries, and observed execution when they affect the selected
objective or a material conclusion. Existing reports are evidence only for the revision, configuration,
environment, and scope that produced them.

When execution characteristics are material to the selected objective or planned commands, classify the
applicable test groups by execution dependency:

- `local-hermetic`: runs on the local machine without external network access or shared services;
- `local-service`: runs locally but needs a managed browser, container, database, queue, or other local
  service; or
- `external-network`: contacts a remote service or depends on remote availability, credentials, quotas,
  mutable external data, or charges.

Mark a group `slow` separately when repository configuration, retained timings, CI placement, or an
observed run shows that its runtime materially delays the expected feedback loop. Do not infer `slow`
from test level or impose a universal duration threshold. Record the expected lane when established,
such as local development, pull-request CI, scheduled CI, or release validation.

Read only the applicable stack guidance:

- [Python](references/python.md) for pytest, unittest, Python fixtures, patching, databases, or async code.
- [React and Next.js](references/react-nextjs.md) for component, browser, route, action, middleware,
  rendering, caching, authentication, or hydration behavior.

When a frontend and Python service interact, apply both references and inspect whether their tests prove
the same request, response, serialization, status, and error contract. Independently passing mocked tests
do not establish integration.

## Trace credible proof

For each important behavior, trace representative evidence:

```text
test input -> exercised production path -> relevant boundary -> assertion
```

Ask:

1. What intended observable behavior or invariant does the test protect?
2. What plausible defect should make it fail?
3. Does the test exercise the path and boundary needed to detect that defect?
4. Do its assertions distinguish success from the plausible failure?
5. Does existing evidence already protect the same risk more directly or at a stronger boundary?
6. Is the expected result or oracle independent of the implementation being tested?
7. For a negative case, does execution reach and fail at the boundary the test claims to protect?

One test may be the primary proof for a behavior without prohibiting legitimate overlapping tests. Tests
at different levels are not duplicates when they protect different failure modes, such as local decision
logic, an integration contract, and real browser wiring.

For a balanced audit or an objective concerning test value, assertion strength, duplication, or test
seams, read [junk-test patterns](references/junk-test-patterns.md). Also read it when a candidate matching
one of those concerns emerges during another audit. Apply the patterns to the smallest relevant unit: an
individual test, assertion, parameter case, mock, fixture, helper, or supporting production seam. A pattern
match is an investigation lead, not an automatic finding or deletion reason. Determine what failure the
candidate can actually detect and apply the reference's retention guidance before reporting it.

Assess only weaknesses supported by the inspected evidence:

- material behavior or failure paths without credible proof;
- weak, irrelevant, or non-discriminating assertions;
- tests that are present but not collected or run in the claimed workflow;
- mocks, fakes, seams, snapshots, or fixtures that bypass or distort the claimed behavior;
- coupling to replaceable implementation details that creates churn without protecting a contract;
- duplicate evidence that adds no distinct failure detection;
- shared state, ordering, timing, retry, or environment dependence that can hide instability;
- slow or misplaced feedback whose cost is material; and
- misleading interpretations of coverage, pass counts, or historical results.

For a test presented as regression proof, use available pre-fix execution, retained results, history, or
a safe reproduction to establish whether it failed for the intended reason. When that evidence is
unavailable, state the limitation. Do not infer from absence of historical proof that the test is useless,
and do not require mutation testing or reconstruction of every prior defect.

A test seam is not a defect merely because production code supports testing. Flag it only when it
unnecessarily exposes internals, changes production behavior, or permits tests to bypass the path they
claim to prove. Do not impose a universal unit, integration, or end-to-end distribution.

## Execute proportionately

Start with source, configuration, collection, and retained-result inspection. Run the cheapest existing
focused command that can resolve a material uncertainty. Appropriate routine execution includes:

- repository-native test collection or listing;
- a focused existing test command;
- existing coverage tooling for a named coverage question; and
- a small, disclosed number of repeats for a specific instability hypothesis.

Run bounded `local-hermetic` tests automatically when they are safe and relevant to the audit. Treat
`local-service` tests as local execution, but inspect their setup and shared-data effects before running
them.

Before running any `external-network` or `slow` group, honor a policy already stated by the user or
repository. Otherwise give the user one concise choice:

- run all applicable external-network and slow tests automatically within disclosed bounds;
- ask before each such command; or
- skip them and report what remains unverified.

Do not ask again during the same audit unless newly discovered execution has materially different cost
or side effects. In unattended work with no applicable policy, do not run external-network or slow tests;
continue the audit and report the skipped execution and its effect on the conclusion. Never treat a skip
as a test failure.

Inspect commands before running them when they may contact external services, require credentials, or
modify shared data. Follow repository instructions and the authority of the request. Local runner caches
and temporary outputs are execution effects; report them accurately when material.

Do not install tooling, create browser infrastructure, add coverage gates, or change runner
configuration merely to complete the audit. Report the resulting verification limit. Do not run
mutation testing or source-deletion probes as part of this audit. Existing mutation evidence may inform a
finding, but a surviving mutant is an investigation lead rather than automatic proof of a missing test.
A few passing repeats do not prove that a test is non-flaky.

## Report findings

Apply the local [clear findings guidance](../audit-codebase/references/actions-and-methods/documentation.md#write-clear-findings).
Preserve governing clauses, requirement IDs, technical meaning, and evidence limits.
Return these elements in order. A focused audit can use a few paragraphs without headings:

1. **Overall assessment.** State the audited scope, selected objective and strongest supported
   conclusion. Explain why the leading recommendation matters most, including uncertainty that
   could change it.
2. **Existing protection.** Summarize only the retained tests or controls needed to understand a
   recommendation or retention decision. Distinguish present tests from collected, executed and
   credible protection where it matters. Do not reproduce a test inventory.
3. **Recommended changes and decisions.** Name what should change and the affected behavior and
   component. Explain the problem and location, evidence, consequence, additional benefit and likely
   effort. Distinguish a `confirmed problem` from a `suspected gap`. Explain the intended improvement
   independently of any suggested remedy. Include material scope, behavior and distinct failure
   detection to preserve before the reader selects a change. Keep the governing source and
   item-specific uncertainty beside the conclusion. Rank actionable changes and unresolved decisions,
   keep independently selectable choices separate, and identify dependencies and the next action.
4. **Retain, defer and limits.** Explain material retention or deferral choices not already covered.
   State what was executed, inspected only or left unassessed, with execution effects and limitations.
   Distinguish retained results from fresh runs. Include execution profiles and the selected
   external-network and slow-test policy when execution characteristics were assessed or commands considered.
   Do not repeat limitations already beside their findings.

Prioritize additional protection of important behavior and reduction of maintenance burden within
the selected objective. Compare consequence, exposure, confidence and dependencies against existing
controls. Use implementation and verification effort, disruption and upkeep to judge feasibility and
sequence. Explain why the leading choice matters more than plausible alternatives; cheap cleanup
must not displace consequential missing protection. Use supported qualitative estimates rather than
inventing hours, numerical scores or an automatic benefit-to-cost ratio.

Use severity only to express consequence:

- **High:** important behavior can regress without the claimed protection, or relevant tests demonstrably
  do not run or exercise the claimed path.
- **Medium:** a meaningful assertion, boundary, reliability, or maintainability weakness has a credible
  consequence.
- **Low:** localized fragility or inefficiency has limited consequences.

Keep severity, confidence and implementation priority distinct. Print severity or confidence only
when it helps the reader. Keep a potentially high-impact suspected gap visibly suspected.
Deduplicate findings around causes and combine compatible observations. State shared qualifications
once. Do not force empty categories, repeated item fields, composite scores, universal thresholds,
test ratios, deletion targets or implementation plans. `No material findings in the inspected scope`
is valid; it is not a completeness claim.

When selected findings are taken forward, pass their intended improvements, source evidence, behavior
and constraints to retain, evidence limitations, unresolved decisions and next justified action to the
user's preparation process or active lead. Reuse existing task records and permission limits. Return
delegated findings to the broader assessment owner for reconciliation.
Selection alone grants no implementation permission. Keep the explicitly authorized cleanup path below.

## Apply authorized fixes

When the user explicitly requests fixes, change only what resolves supported findings. Preserve the
governing behavior, use repository conventions, and run the focused check followed by the relevant
affected suite or static checks. Apply the reference's [pruning guidance](references/junk-test-patterns.md#prune-coherent-groups)
before deletion. Execute supported removals and consolidations within the requested scope; do not stop
at recommendations when cleanup is authorized. Do not weaken assertions or bypass production paths
merely to make tests pass. A pre-existing failure needs diagnosis; it is not permission to delete the test.

Remove fixtures, helpers and imports made unused by the cleanup after checking their other users.
Identify obsolete production wrappers, exports or injection hooks that the cuts could also remove.
Change those only when the user's requested scope includes production refactoring; otherwise report
the exact follow-up. Do not preserve unnecessary test-support aliases or manufacture replacement tests
just to keep the old structure. Report what was removed or consolidated, useful coverage retained, and
checks actually run. A green suite after deletion does not establish that the removed coverage was redundant.

If a finding requires a product requirement, architecture, technical design, production implementation,
security review, or new test infrastructure, identify that receiving concern rather than solving it
inside the audit without authority.

## Completion

The audit is complete when:

- its target, objective, and evidence limits are clear;
- collection and CI wiring have been inspected when they affect the objective or a material conclusion;
- test groups considered for execution have an evidence-backed execution profile and any material slow
  classification;
- behavior relevant to the objective has been compared with actual test paths and assertions;
- material junk-pattern candidates encountered within the objective have been assessed at their exact
  location against the retention guidance;
- material findings provide evidence, consequence, and a useful action;
- executed commands and their results are reported accurately; and
- unsupported assumptions, unavailable verification, and material unassessed dimensions remain explicit.

Completion means the assessment is finished, not that tests pass or every weakness has been repaired.
