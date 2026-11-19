# Engineering standards methodology

Technical standards define the properties a codebase should preserve, the conditions under which
those properties apply, and the evidence needed to assess them. Their purpose is to protect useful
behaviour and make the code safer to change.

This methodology connects the [standards library](references/select-relevant-standards.md)
to codebase improvement, assessment, and verification. It also explains how to adopt standards
when needed. It uses the four skills in this collection. Each skill's user guide provides installation instructions
and example requests.

## Understand the standards

The [requirement areas](references/select-relevant-standards.md#requirement-areas) cover
domain operations, design boundaries, data, communication, verification, documentation, agent
instructions, and development tooling. The library distinguishes:

- Requirements that define what must hold within an adopted scope.
- Contributor actions that apply when their stated conditions occur.
- Methods and examples that explain how to achieve or assess the required outcome.

For example, [DOMAIN-R01](references/requirements/domain.md#domain-r01) concerns ownership
of domain operations. [VERIFY-A03](references/actions-and-methods/verification.md#verify-a03)
requires evidence that affected safeguards reject an invalid case and accept a valid control.
A valid control is a valid case that must continue to succeed. Each provision applies under its
stated conditions.

The baseline is the set of requirements accepted for this repository, not whatever passes its
current checks. It can consist of existing local rules without adopting this library. Selected
shared requirements also have a retrievable source revision, scope, exceptions, and transitions
recorded in `AGENTS.md` or referenced policy. Installation and assessment do not adopt standards.
Existing obligations, tools, and required checks remain in force unless an authorised change revises them.

## Prefer protection that prevents repeated mistakes

Agents copy patterns in the code they change. A workaround can become the example for the next
contribution. Lauren Tan's approach is to turn recurring corrections into better APIs, architecture,
and executable checks, then inspect evidence of the resulting behaviour.

<a id="correction-hierarchy"></a>

![Lauren Tan's inverted trust pyramid with codebase, static analysis, verification, prose, and human review.](images/lauren-tan-trust-pyramid.png)

*Lauren Tan's trust pyramid from the closing recap of All Code Is Slop (Except Mine). The verification layer includes formal and runtime verification.*

The slide includes tests under the broad label "static analysis." Here, static checks inspect
code, while tests execute it. The layers complement each other. They do not prescribe a fixed
allocation of effort or require every project to adopt every verification tool.

## Improve an existing codebase

Start with a bounded outcome under the repository's existing requirements. An ordinary repair
does not require a standards-adoption project or a new baseline audit. If the repair is already
agreed and understood, proceed to implementation and verification. Use assessment to resolve a
question, and reuse adequate evidence and accepted decisions.

### 1. Choose the question and scope

Identify the affected behaviour, callers, and failure conditions. Start from accepted requirements
and supported use. Code and tests establish current behaviour and assumptions, not independently
what the system should do. Clarify consequential ambiguity before calling it a defect.

Choose the skill that answers your question:

| Developer's question | Skill |
|---|---|
| What should we simplify or strengthen? | [Audit-codebase](SKILL.md) assesses standards and maintainability and prioritises improvements. |
| What do our checks actually prove? | [Audit-verification](../audit-verification/SKILL.md) assesses coverage, evidence, execution, enforcement, and maintenance burden. |
| Which tests miss failures, mislead us, or cost more than they protect? | [Audit-tests](../audit-tests/SKILL.md) examines bounded Python, React, or Next.js tests and their distinct protection. |

These are alternatives or targeted contributions, not three required audits. Assessments are
read-only by default. An explicit test-fix or pruning request permits supported `audit-tests`
cleanup within scope. Other implementation follows the authorised execution workflow.

### 2. Trace the behaviour and make the finding useful

Follow the supported path through callers, implementation, configuration, and checks. Distinguish
an implementation failure from missing evidence, unclear intent, a proposed adoption, or an
optional improvement. A gap in evidence can justify a focused check before changing code.

For a hypothetical job service, a useful finding might be:

> A job may complete only while running and with an output record. The worker uses `complete_job()`,
> which enforces that rule, but the admin command writes success directly. Existing tests cover
> the worker, leaving the admin path unverified. Route the command through the supported operation,
> then demonstrate rejected completion without an output and successful valid completion.

The finding identifies an accepted outcome, a concrete bypass, an evidence limit, and a repair
that can be checked. It does not require a new report format or claim whole-repository conformance.
Honour scope exclusions and distinguish implementation from fixtures and supporting evidence.

### 3. Choose one worthwhile improvement

Prioritise consequence, exposure, recurrence, uncertainty, and expected maintenance benefit.
A past incident is useful evidence, not a prerequisite for improving a supported risky path.
Compare the proposed repair with retaining the current design. Keeping a useful design is valid.

Repeated missing-output failures across supported callers justify protecting completion centrally.
In the example, reusing the worker's operation is a smaller first change than introducing another
service layer. A supported concurrent cancellation path can justify race-focused verification.
An imagined concurrent path does not by itself justify building a formal model.

Choose the smallest change that meets the applicable requirements. Fixing an existing obligation
can proceed under the existing baseline. If the proposal introduces or changes repository-wide
requirements, use the adoption procedure below before treating those requirements as binding.

### 4. Implement and verify the selected outcome

For an authorised repair, use [apply-repo-standards](../apply-repo-standards/SKILL.md) to carry relevant
adopted guidance, source revision, scope, exceptions, and required checks into the existing
implementation and review workflow. Reuse existing authorisation. The skill adds no separate
approval round, general assessment, or new standards adoption.

Start the job repair with the supported completion operation and meaningful invalid and valid
cases through the affected caller. A shared function helps only if supported writers use it and
the storage update enforces the conditions when it commits. Then choose additional protection
where a specific remaining weakness justifies it:

| Protection | When it adds value |
|---|---|
| Codebase design | A rule is duplicated or bypassed. Give it an owner, migrate affected callers, and protect the coordinated update. Types can distinguish identifiers and valid states. |
| Automated checks | A plausible regression remains possible. Test rejected and valid completion. Add database evidence when the rule depends on storage behaviour. Import checks enforce declared dependency boundaries, not every possible data write. |
| Runtime and formal verification | Operate the supported entry point and inspect its result. Consider modelling consequential state interactions when existing evidence leaves them uncertain. |
| Prose | The rule, supported operation, or verification commands are hard to find or require context. Explain them where contributors use them. |
| Human review | Judge whether the result meets the need and whether consequential failures remain unprotected. Preserve required review and delivery procedures. |

These are choices, not a checklist of tools to add. Preserve existing required checks while
selecting evidence for the new claim. A typed output identifier does not establish that the output
exists. A mocked write does not establish database behaviour. A screenshot of success does not
establish that the result was stored. A model supports its represented properties and assumptions,
which still need to match the implementation.

Check that intended tests are selected and failures propagate. Hooks provide early feedback but
can be bypassed. A CI declaration does not establish merge enforcement. Required failures block
merging only when merge protection requires the relevant checks. Missing or unexpectedly skipped
work is not verified protection.

The change is ready for the repository's review and delivery process when the selected outcome
works in the affected supported paths, changed safeguards distinguish invalid and valid cases,
and required checks pass. Retain the checked revision, results, and remaining limits in the
existing task or review record. Report blocked checks as unverified rather than claiming completion.
Assessment skills can use existing checks and safe probes, but do not automatically build runtime
drivers or formal models. The active lead retains implementation, permissions, review, and delivery.

### 5. Reassess when the evidence changes

Revisit the affected scope after recurring defects, substantial changes, or new evidence about a
safeguard. Confirm that protection still works and its maintenance cost remains justified.
Deleting redundant tests can improve feedback when distinct failure detection remains. Decline a
new lint rule when its noise and upkeep outweigh the protection it adds.

Keep historical findings tied to the rules that applied at the time. Revise the baseline only
through an agreed policy decision. Tan's investment principle is to prevent new instances of an
anti-pattern, clean up existing instances, and strengthen verification before expanding automation.

## Adopt or revise standards when needed

Use [audit-codebase](SKILL.md) to compare current obligations and protection with
worthwhile adoption candidates. Consider both existing controls and consequential gaps. Existing
support does not automatically justify adoption, and a missing control does not make a relevant
requirement inapplicable.

Evaluate benefits, alternatives, disruption, and ongoing cost. A proposed adoption needs confirmation
before it is recorded. Permission to edit policy or delegate selection does not itself accept the
proposal. An exact selection already confirmed needs no repeated approval. When requested,
`audit-codebase` can record it using the [standards policy procedure](references/update-repo-standards.md).

Record the source revision, applicability, exceptions, transitions, and controls. Keep required
controls distinct from those implemented and verified. A policy declaration does not establish
that a missing control works. Then apply the agreed baseline during subsequent changes without
repeating the adoption decision for every repair.
