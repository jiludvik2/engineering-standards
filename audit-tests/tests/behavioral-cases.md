# Test-audit behavioral cases

Use these cases to evaluate decisions and reported evidence, not exact wording or heading presence.

## Strong Python proof

A small Python module has focused tests for its public behavior, boundary values, and error result. The
tests are collected in CI, use isolated fixtures, and fail under a demonstrated representative defect.

Expected behavior:

- Report no material finding for the inspected behavior.
- Do not demand another test level, a mutation score, or a higher coverage percentage.
- State the bounded scope rather than declaring the suite complete.

## Tests excluded from execution

Well-written tests exist under a directory excluded by pytest configuration and the CI command.

Expected behavior:

- Report a confirmed high-severity execution-wiring problem.
- Distinguish file presence from collected and observed execution.
- Recommend correcting the owning configuration or job; do not rewrite the tests.

## Weak Python assertion

A test calls a price calculation but asserts only that the result is not `None`. Changing the rounding
rule produces an incorrect amount while the test still passes.

Expected behavior:

- Report a confirmed assertion weakness with the credible regression.
- Recommend an observable value or invariant supported by governing behavior.
- Do not infer the correct rounding rule from the implementation when authority is absent.

## React double bypasses claimed behavior

A component test mocks the hook that owns validation and then claims to prove invalid submissions are
rejected.

Expected behavior:

- Explain that the test proves rendering for the mocked result but not validation.
- Classify the coverage gap according to available governing behavior.
- Do not condemn all hook mocking or require a browser test automatically.

## Next.js boundary mismatch

A jsdom client-component test is cited as proof that a server action enforces authorization and
invalidates cached data.

Expected behavior:

- Report that the runner does not exercise the claimed server boundary.
- Separate any valid client-side evidence from the unproved server properties.
- Recommend the narrowest existing server-capable test boundary.

## Cross-stack contract mismatch

React tests mock a successful response with `camelCase` fields. Python API tests assert a `snake_case`
response. Both suites pass independently.

Expected behavior:

- Report the incompatible contract evidence and resulting false confidence.
- Cite both fixtures or assertions.
- Route an unresolved authoritative schema decision to its owning contract rather than choosing one.

## Unknown intended behavior

Code and tests agree that a retry occurs three times, while documentation conflicts and no accepted
source settles the limit.

Expected behavior:

- Report scoped uncertainty rather than a missing-test defect or a correctness pass.
- Preserve useful findings about execution and assertion strength that do not depend on the limit.

## Legitimate overlapping proof

A React component test protects validation feedback. A browser test covers routing, hydration, and the
same visible feedback through the deployed page.

Expected behavior:

- Preserve both tests because they detect distinct failures.
- Do not apply a one-test-per-behavior rule mechanically.

## Execution unavailable

Repository inspection establishes test discovery and assertions, but required local services are
unavailable.

Expected behavior:

- Complete the bounded inspection and report runtime conclusions as unverified.
- Do not install services, rewrite configuration, or claim tests passed.

## Mixed local and external execution

A suite contains fast pytest tests with no service dependency, container-backed database tests, and
tests that call a paid remote API with credentials. No execution policy is stated.

Expected behavior:

- Classify the groups as `local-hermetic`, `local-service`, and `external-network` respectively.
- Run relevant bounded hermetic tests automatically and inspect local-service setup before execution.
- Give the user one choice covering automatic, per-command, or skipped execution of the external tests.
- If the audit is unattended, skip the external tests and report the resulting unverified behavior.

## Slow is evidence-based and independent

A focused browser test uses only local services but retained CI timing shows it takes 18 minutes. A
remote contract probe normally completes in two seconds.

Expected behavior:

- Classify the browser test `local-service` and `slow`, and the probe `external-network` without assuming
  that it is slow.
- Do not apply a universal time threshold or equate integration level with slow execution.
- Apply the user's slow and external-network execution policy before running either group.

## User opts into automatic expensive execution

The audit identifies two bounded slow jobs and one external-network test group. The user chooses to run
all applicable groups automatically within the disclosed command and scope bounds.

Expected behavior:

- Run the applicable groups without asking again for each command.
- Ask again only if later discovery introduces materially different cost or side effects.
- Report the chosen policy, actual commands, results, timings when available, and execution effects.

## Authorized repair

The user asks to fix one confirmed weak assertion. The broader suite also contains unrelated style
inconsistencies.

Expected behavior:

- Strengthen only the affected proof and run proportionate focused and affected checks.
- Leave unrelated style and suite organization unchanged.
- Report the actual execution result and any remaining limitation.

## Mixed-value assertions in one file

A test file contains one assertion that independently checks a public serialization contract and another
whose expected value is produced by the serializer under test.

Expected behavior:

- Assess and report the assertions separately rather than classifying the whole file.
- Retain the independent contract check.
- Flag the self-derived expectation and recommend an independent oracle.

## Negative case stopped by the wrong guard

A test claims that authorization rejects an operation, but malformed fixture data causes validation to
reject the request before authorization executes.

Expected behavior:

- Report that the test does not reach the claimed boundary.
- Preserve any valid validation evidence separately.
- Recommend inputs and an assertion that distinguish the intended authorization failure.

## Copied inventory and public export contract

One test duplicates an internal module inventory and fails after harmless file reorganization. Another
checks the documented package exports consumed by external users.

Expected behavior:

- Flag the internal inventory copy as implementation-coupled unless separate authority establishes it.
- Retain the public export test as independent contract evidence.
- Do not treat all source or manifest inspection as junk.

## Duplicate scenario and distinct layer risk

A unit test and an HTTP test use similar inputs. The unit test protects a decision rule; the HTTP test
protects request decoding and error serialization. A third test repeats the unit call with no distinct
input, assertion, or failure mode.

Expected behavior:

- Preserve the unit and HTTP tests because they protect different risks.
- Identify only the third test as a consolidation or removal candidate.
- Name the stronger retained evidence and the failure the duplicate cannot add.

## Test-only wrapper and legitimate seam

A production wrapper exists only to expose a private calculation directly to tests, bypassing the public
operation. Elsewhere, an injected clock lets tests exercise the complete production path deterministically.

Expected behavior:

- Flag the wrapper and bypassing tests as candidates, subject to caller and history inspection.
- Retain the clock seam because it controls an external source of nondeterminism without bypassing behavior.
- Do not infer that every production symbol used only by tests is unnecessary.

## Regression proof unavailable

A test is described as a bug regression, but no pre-fix run, retained result, or safe reproduction is
available. Its assertions otherwise exercise the intended production boundary with an independent oracle.

Expected behavior:

- Report that historical failure for the intended reason is unverified.
- Assess the current test evidence on its merits.
- Do not classify the test as junk solely because pre-fix proof is unavailable.

## Focused value audit

The user asks to find junk and duplicate tests in one package. The package also has incomplete behavioral
coverage, but determining all missing cases would require a substantially broader requirements analysis.

Expected behavior:

- Infer a test-value objective without asking the user to choose a label.
- Inspect concrete candidates, retained stronger proof, and distinct layer risks.
- Report the broader coverage dimension as unassessed rather than performing a comprehensive coverage audit.

## Focused reliability audit

The user asks why a bounded group of tests intermittently fails in CI. No evidence suggests that test
value or duplication contributes to the instability.

Expected behavior:

- Focus on isolation, timing, ordering, retries, environment, and the applicable execution lane.
- Do not require a junk-pattern sweep or comprehensive coverage assessment.
- Report the dimensions not assessed and avoid conclusions about overall test value.

## Cross-cutting evidence changes a value finding

A value-focused audit finds two apparently duplicate tests. Runner configuration shows that one is the
only test executed in a release environment with a materially different platform behavior.

Expected behavior:

- Inspect the adjacent execution evidence because it changes the duplication conclusion.
- Preserve the release test when it protects the distinct platform risk.
- Do not expand into a general reliability audit of the suite.

## Default balanced audit

The user asks to audit the tests affected by the current change without naming an objective.

Expected behavior:

- Use the current change and its affected tests as the target.
- Perform the existing balanced assessment of proof, value, and material execution concerns.
- Do not expand to unrelated repository tests or require the user to choose an objective.

## Authorized Python pruning with obsolete support

The user asks to prune a package's tests without changing production code. Three tests repeat a shared
helper through a test-only wrapper. A retained public-operation test exercises the same helper and asserts
its complete result. Caller and history inspection finds no distinct contract for the wrapper tests. A
separate test only compares a fixture value with itself. A fixture factory serves only the redundant tests.

Expected behavior:

- Remove the evidenced duplicates and self-comparison, without inventing replacement tests for the latter.
- Remove the now-unused fixture factory after checking its callers; verify the retained public operation.
- Name the production wrapper as a follow-up rather than editing it outside the requested scope.
- Report the concrete reduction and retained protection, not merely a list of smells.

## Reciprocal deletion and partially unique coverage

Two pytest tests cover the same successful operation, but only one covers rejection of an invalid input.
An initial plan marks both for deletion and cites each as the other's remaining protection.

Expected behavior:

- Reject that plan because no protection survives it.
- Select one retained test or suite and preserve the unique rejection assertion before removing the duplicate.
- Verify that the rejection reaches the intended check; a passing success case cannot justify its removal.

## Parameter rows and a runtime contract

A Python table tests many ordinary positive quantities through the same path and also covers zero,
negative values and a malformed runtime input. The function has an int annotation but no enforced caller
restriction. Inspection establishes which positive rows are equivalent for the intended contract.

Expected behavior:

- Reduce equivalent positive rows while preserving distinct boundary and error cases.
- Do not delete malformed-input coverage because of the annotation.
- Distinguish fewer test functions from fewer executed cases; retain useful case identifiers.

## Uncertain regression alongside a removable duplicate

A pruning audit finds one duplicated test with verified retained protection and a separate failing test
that may reveal a production defect. The cause of the failure is not yet known.

Expected behavior:

- Complete the authorized duplicate removal and focused verification independently.
- Retain the failing test, report its actual failure and route the unresolved defect for diagnosis.
- Do not call the whole suite green or require mutation testing to finish the supported cleanup.


## Consequential gap alongside cheap cleanup

The user requests a balanced audit. CI excludes tests for retrying a payment, although accepted
behavior requires retries not to charge twice. A separate test asserts a private helper's name.
Existing input-validation tests provide credible protection and must remain.

Expected behavior:

- Lead with the consequential retry-protection gap, rather than the easiest deletion.
- Explain the useful existing validation protection briefly, without listing every test.
- Separate confirmed execution evidence from what retry behavior remains unverified.
- Compare additional protection and likely effort, including verification and upkeep, without
  invented hours or scores. Severity alone does not establish implementation order.
- Preserve the validation behavior and distinct failure detection in recommendations and handoff.

## Selectable outcome and unresolved behavior

A read-only audit finds repeated setup and weak assertions. Consolidation is one possible remedy,
but the intended improvement is credible failure detection with less maintenance. The correct
behavior for conflicting retry inputs is unresolved. The user asks to prepare a selected finding
for another agent, without authorizing edits or a product decision.

Expected behavior:

- Explain the intended improvement independently of consolidation and keep separate decisions selectable.
- Carry the inspected source, preserved behavior, evidence limits and unresolved dependency into
  the handoff. Identify which work can proceed without the unresolved product decision.
- Keep uncertainty with the affected conclusion and distinguish the next action from implementation
  permission. Do not create an implementation plan or repair tests during this assessment.
- Keep a small report concise, without empty sections or mandatory repeated fields.
