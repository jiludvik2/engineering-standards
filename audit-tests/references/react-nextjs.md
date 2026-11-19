# React and Next.js test audit guidance

Load this reference only when the audited scope contains React or Next.js behavior. Detect the installed
versions, runner, DOM or browser environment, and repository conventions before applying
version-sensitive expectations.

## React behavior

- Prefer evidence through user-observable roles, names, text, state, navigation, and effects. A test may
  inspect component APIs or structural output when those are the actual contract.
- Check that interactions use the configured user-event or browser mechanism and that assertions occur
  after relevant asynchronous updates settle. Arbitrary sleeps are evidence of a timing risk, not an
  automatic defect without consequence.
- Accessible queries often provide stronger behavioral evidence than test IDs or CSS selectors. Do not
  replace a stable project-specific selector when accessibility is not the tested contract and the
  alternative would be less reliable.
- Inspect whether mocked hooks, components, providers, timers, or network calls remove the behavior the
  test claims to protect. Mocking itself is not a defect.
- Snapshots can protect stable serialized or visual structure, but a large snapshot is not evidence of
  meaningful behavior merely because changes are reviewed.

## Next.js boundaries

Classify the behavior before judging its test:

- client component and browser interaction;
- server component rendering or data access;
- route handler or public HTTP contract;
- server action and its validation, authorization, mutation, or invalidation behavior;
- middleware, routing, redirects, headers, or cookies;
- caching, revalidation, streaming, hydration, or client/server composition.

Confirm that the runner and environment can exercise the relevant boundary. A DOM component test does
not prove server execution, middleware, caching, authentication integration, or hydration. A direct
function call to a route handler may prove handler logic without proving deployed routing or platform
behavior. Require broader proof only when the material risk exists at that boundary.

## Browser and cross-boundary evidence

- Use an existing browser runner when browser APIs, navigation, hydration, accessibility interaction,
  or full wiring is the uncertainty to resolve. Do not create browser infrastructure for the audit.
- Distinguish a local browser using intercepted or local traffic from a browser test that reaches a
  deployed environment, third-party identity provider, remote API, CDN, or other external service.
  Local Playwright execution does not by itself make the test `local-hermetic`.
- Use configured projects, tags, CI jobs, retries, and retained timings to establish whether browser or
  full-stack tests are deliberately placed in a slower feedback lane.
- Check whether network mocks match the authoritative API contract. Independently maintained frontend
  and backend fixtures may agree with their own tests while disagreeing with each other.
- Preserve distinct tests when component evidence diagnoses local behavior and a browser test protects
  routing or integration. Similar user scenarios do not by themselves make the tests duplicates.
