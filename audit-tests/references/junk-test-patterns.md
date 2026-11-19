# Junk-test pattern guidance

Use these patterns to find tests that create confidence or maintenance cost without independently
protecting the behavior they claim. Apply them below file level. A file may contain both useful and junk
tests, and one test may contain both meaningful and ineffective assertions.

## Investigation patterns

Inspect a candidate when it contains one or more of these patterns:

- no assertion or observable completion condition;
- a value compared with itself, copied unchanged, or checked only for existence when its meaning matters;
- an expected value produced by the function, helper, renderer, serializer, or decision logic under test;
- copied source text, imports, manifests, inventories, export lists, or configuration with no independent
  contract being enforced;
- a private predicate, exact call shape, or internal sequence already proved at an observable boundary;
- repeated parameter cases or tests that invoke the same contract without detecting a distinct failure;
- a provider-specific replay of shared behavior without a provider-specific risk;
- a mock that implements the behavior asserted by the test, or one identical mock used for materially
  different collaborators;
- a fixture that supplies the receipt, admission, callback order, identifier, or persisted value that the
  production path is supposed to create;
- persistence asserted against a fake or store that the exercised production path never writes;
- a capability flag, registration entry, or declared option checked instead of exercising the delivery,
  acknowledgement, or behavior it promises;
- a negative case that passes because a different guard, earlier error, fixture failure, or unreachable
  path rejects the input;
- a test name, fixture name, or comment that claims stronger behavior than its input and assertions prove;
- a production export, global, wrapper, flag, or injection hook retained only so tests can avoid the real
  boundary; or
- dead production or test-support code whose only apparent purpose is satisfying the test suite.

These patterns overlap deliberately at the point of evidence, but do not constitute separate finding
categories. Report the underlying proof defect once.

## Retention guidance

Keep a superficially suspicious test when it independently protects a meaningful contract or failure
mode. Relevant contracts may include a public API or protocol, security boundary, storage or migration
behavior, configuration default, packaging surface, generated or cross-language output, exact externally
visible key, path, byte sequence, or observable ordering.

Source inspection can be appropriate when source or generated output is itself the contract and the check
survives behavior-preserving internal refactoring. An assertion-free test can be appropriate when successful
completion is the observable contract and the test would fail on the material error. A test seam can be
appropriate when it preserves the production path while controlling an external, nondeterministic, or
otherwise irrelevant dependency.

Before reporting a candidate, establish:

1. The exact test element and the behavior it claims to protect.
2. The credible defect it can actually detect.
3. Whether its oracle and side effects are independent of the subject.
4. Whether stronger evidence covers the same defect or another layer protects a distinct risk.
5. Whether the appropriate action is removal, consolidation, strengthening, relocation, or retention.

Do not classify a whole test file from one candidate, assume static or slow tests are junk, or recommend
removal solely because a test resembles implementation. When uncertainty remains material, report a
suspected gap and the evidence needed to resolve it.

## Prune coherent groups

For a pruning request, look for a smaller way to protect the behavior before polishing individual tests.
Group candidates by the contract and production path they exercise. Consider repeated helper tests,
provider copies of shared behavior, redundant parameter rows, and fixtures maintained only for those tests.
Choose a primary retained test or suite for each affected contract. Another layer earns its place when
it catches a distinct failure or materially improves diagnosis or reliable execution.

Extend the candidate evidence above with the exact tests or rows to remove, merge, move, or rewrite;
the tests that will remain; and the setup or support code the change makes unnecessary. Read the complete
candidates and relevant production callers, overlapping tests, CI selection and history. Inspect dependency
code or types when a deletion claim depends on their behavior. Keep this evidence with existing findings;
no separate inventory of every unchanged test is needed.

For each proposed cut, explain what failure it detects and why the retained assertions still detect it.
When no meaningful contract exists, explain why removal needs no replacement. During authorized cleanup,
delete that test without adding another ceremonial check. Similar names, equal line coverage or the same passing result do not establish
redundancy. Preserve distinct error paths, boundary values, concurrency, runtime validation and external
contracts even when their setup looks alike. A type annotation alone does not enforce a Python runtime value.

Judge protection after the whole proposed change. Two tests both marked for removal cannot justify each
other. Move unique useful assertions into the retained test and verify that path before removing their old
home. Parametrization can simplify duplicated code without reducing the cases executed; prune equivalent
rows only when they add no distinct protection. Keep the failing case identifiable.

Do not substitute a mocked path for a real integration merely to shrink the suite. Resolve material
uncertainty about a cut with focused inspection or existing tests, or retain that candidate with the open
question. Uncertainty about one candidate does not block independent, evidenced cuts. Within authorized
cleanup, prefer removing proven redundancy over merely renaming it or rearranging the same tests.
