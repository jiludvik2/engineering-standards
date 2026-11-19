# Use audit-codebase

Use `audit-codebase` to assess standards and maintainability or record accepted repository-local
standards policy. A broad assessment compares current obligations with worthwhile shared candidates.
A focused assessment answers a bounded structural question. Assessment returns recommendations
without changing files. Policy authoring edits local instructions when expressly requested.

For the purpose and expected benefits of the standards, see
[Engineering standards methodology](methodology.md).
For ordinary implementation, read the standards selected by repository `AGENTS.md` directly.
Invoking this assessment is not a coding prerequisite.

## Install the collection

From this repository's root, with Python 3.10 or later:

```sh
python3 scripts/install.py --target /absolute/path/to/project/.agents/skills
```

The installer copies all four skills and the bundled library, preserving their local references.
It refuses existing destinations. Keep or back up an existing installation before replacing it.
Installed copies do not depend on this checkout. Restart your agent session to refresh discovery.
Installation does not adopt standards or pin the revision your repository accepts.

Without installation, ask the agent to read `audit-codebase/SKILL.md` from this checkout.
For a portable copy, keep the complete four-skill collection. The library includes adapted design
and verification material identified in [third-party notices](THIRD-PARTY-NOTICES.md).

## Find the maintained guidance

| File or group | Responsibility and when to read it |
|---|---|
| [SKILL.md](SKILL.md) | Complete assessment procedure and operation selection. Use for broad or focused assessment, or to enter expressly requested policy authoring. |
| [Select standards](references/select-relevant-standards.md) | Bundled applicability, reference types, component, technology and lifecycle selection, and the single task lookup. Read directly for implementation within selected standards. |
| [Update repository standards](references/update-repo-standards.md) | Conditional procedure for confirming proposed adoption and recording accepted local policy choices. Owns source discovery, revision identity, policy references and verification. |
| [Requirement areas](references/select-relevant-standards.md#requirement-areas) | Required properties grouped by protected outcome or technology profile, with setup and technology conditions retained in each relevant group. |
| [Actions and methods](references/select-relevant-standards.md#find-guidance-for-the-task) | The selector links conditional contributor actions and descriptive methods by task. Design, domain, data, communication, verification, operation, documentation, agent instructions, setup, and technology content have concrete owners. VERIFY owns the general verification requirements, actions, and methods. Topic-specific verification stays with its area. |
| [Legacy identifiers](references/legacy-ids.md) | Complete translations from earlier provision IDs and method headings. Historical revisions keep their original paths and adoption meaning. |
| [Complete a job](references/examples/complete-a-job.md) and [Submit an order in Python](references/examples/submit-order-in-python.md) | Optional illustrations of mechanisms. They are not required application templates or commands to execute. |

Documentation and agent instructions have separate [documentation](references/actions-and-methods/documentation.md)
and [agent instruction](references/actions-and-methods/agent-instructions.md) actions and methods, mirroring the requirement areas.

Language and framework requirements share [one technology document](references/requirements/technology.md).
The [technology methods](references/actions-and-methods/technology.md) describe their mechanisms and evidence limits.

For focused verification assessment, use `audit-verification`. It owns judgments about coverage,
evidence, execution and enforcement, and can use `audit-tests` for detailed test questions.
During a broader assessment, `audit-codebase` reconciles those findings with engineering and
standards concerns and returns one prioritised report.

IDs identify an outcome area or technology profile, independently of the containing filename.
`R` identifies a requirement, `A` a required action under its stated trigger, and `M` a method.
The Python, JavaScript, and React profiles use `PY`, `JS`, and `REACT` prefixes.
For example, [PY-R04](references/requirements/technology.md#py-r04) and
[PY-M02](references/actions-and-methods/technology.md#py-m02) identify a Python requirement and its supporting method.
Shared provisions use their outcome owner's prefix, such as `VERIFY`, `SETUP`, or `DESIGN`.
Moving a provision between documents does not change its ID.

Each requirement has an ID heading beneath a topic group. Read its scope and group conditions,
then follow its enforcement and verification links for protection mechanisms, evidence, and limits.
The prefix helps locate guidance. The requirement's conditions determine applicability.
For a new application frontend under accepted new-repository setup, [REACT-R07](references/requirements/technology.md#react-r07) applies before the language or framework is chosen.
Links to required actions retain those actions' triggers. The links help apply a selected requirement;
they do not adopt standards or require execution during a read-only assessment.

The reader paths are:

```mermaid
flowchart TD
    README[README] --> SKILL[SKILL.md]
    README --> SELECT[select-relevant-standards.md]
    SKILL --> ASSESS[Complete assessment in SKILL.md]
    ASSESS --> SELECT
    SKILL --> POLICY[update-repo-standards.md when policy is requested]
    POLICY --> SELECT
    POLICY -->|records selection in| AGENTS[Repository AGENTS.md or accepted policy]
    AGENTS -->|implementation reads selected revision| SELECT
    SELECT --> REQUIRE[requirements]
    SELECT --> METHODS[area actions and methods]
    METHODS -.-> EXAMPLES[optional examples]
```

Repository `AGENTS.md` or its referenced policy records adopted requirements, source revision,
scope, exceptions and transition. User instructions can also select standards for a task.
Installation, reading and assessment alone do not adopt the library. Existing repositories preserve
their tools and required checks unless a specific adoption is requested. Selected setup requirements
retain their language, purpose, spike and production conditions.

Honour external standards and fixed revisions. A moving installation symlink is a locator, not a pin.
An unavailable selected source leaves dependent conclusions unverified rather than selecting the
installed latest copy. The [selector](references/select-relevant-standards.md#applicability) explains
applicability. The [policy procedure](references/update-repo-standards.md) explains source and path
verification. Read selected sections for their content without recursively following every citation.
Return to the selector when scope or delivery phase changes.

## Request an assessment

The assessment establishes scope and standards, investigates behaviour and develops findings,
then recommends action and reports the result. These stages produce one assessment.

For a broad comparison:

> Use $audit-codebase to assess this repository against my technical standards. Compare adopted
> requirements, current mandates and worthwhile shared adoption candidates. Return prioritised
> recommendations without changing files.

For a focused structural question:

> Use $audit-codebase to assess whether the order-submission interfaces make it easy to bypass
> validation. Focus on callers, ownership and testability. Keep this a bounded structural review.

Give the agent relevant planned work, supported deployment or installation models, known problems
and exclusions. It discovers governing instructions and standards. The assessment distinguishes
repository-wide, component-specific and shared controls, then investigates consequential workflows.
A passing helper test or package check does not establish protection of every consumer.

Expect four parts, scaled to the scope:

1. Overall assessment, including the assessed boundary and most consequential conclusion.
2. A brief account of what existing protection establishes, with only the detail needed to understand
   a recommendation or a supported choice. Mechanism and check inventories remain in the analysis.
3. Concrete recommended changes and decisions, explaining the problem, additional benefit, likely
   effort and why the leading recommendations matter. Independently selectable choices stay separate.
4. Retain, defer and limits, including material coverage, unassessed scope and verification limits.

The report separates current violations, verification gaps, unclear requirements, adoption proposals
and optional improvements. Missing evidence does not prove missing implementation or a skipped past
action. Reports lead with what should change and where, with evidence and material limits beside the
claim. Priority follows important outcomes, consequences and exposure; cost informs feasibility and
sequence rather than a mechanical ratio. A small policy or configuration change can be consequential,
while low-impact housekeeping need not join the main priority list. Verification questions identify
the decision their answer would change. Focused reviews stay within their named boundary.
See the maintained [report contract](SKILL.md#report-the-assessment)
for the full interpretation and completeness criteria.

Assessment is read-only by default and respects archive and other scope exclusions. It uses source inspection,
retained evidence, and permitted bounded probes. It reports missing sources, unavailable checks and
sampling limits without installing dependencies or changing checking policy. A general audit does
not include retired archived implementations merely because an active wrapper reaches them.
It is not a security audit, PR correctness review or implementation brief.

## Record an accepted policy selection

Policy work presents proposed adoption for your explicit confirmation, then records and verifies the
authorised decision. An exact selection you have already confirmed needs no repeated confirmation.

State permission to edit and the accepted selection, or delegate preparation of a bounded proposal:

> Use $audit-codebase to record our accepted selection of DOMAIN-R01 and DOMAIN-R02 from
> `requirements/domain.md` at revision `<accepted-source-commit>` for the billing service.
> Update AGENTS.md or its referenced policy. Reuse the prior assessment after checking for material
> drift. Preserve existing tools and required checks. Report missing controls without implementing them.

Replace the placeholder with the retrievable revision you accepted. To delegate preparation of a bounded proposal:

> Use $audit-codebase to assess ownership and shared entry-point requirements for the billing
> service, then present the proposed selection for my confirmation before recording it in local policy.
> I delegate preparing that proposal within this service. Preserve existing tools and checking policy.
> Keep other standards as proposals.

After an adoption recommendation, the skill asks whether you accept the selection, accept a subset,
or want changes, and waits for your reply. General delegation or autonomous implementation does not
replace this confirmation. See [Confirm proposed adoption](references/update-repo-standards.md#confirm-proposed-adoption).

Writing policy alone does not settle adoption choices. A new broad baseline may need further
assessment. Recording an adequately assessed accepted selection reuses the evidence without another
audit or approval round. The [policy procedure](references/update-repo-standards.md) records the source
location and revision, selection, scope, exceptions, transitions, and controls. Shared prose stays in its maintained
library. Requiring a control does not establish that it is implemented or enforced.

## Continue through the active workflow

Select the recommendations to pursue and authorise adoption where needed. A full standards rewrite
is not a prerequisite for a bounded repair. Take selected recommendations directly to your active
execution workflow, or request an implementation brief from your usual preparation process. Carry the intended
improvements, sources, material constraints, evidence limits and unresolved dependencies through
either route. Preparation is independent of assessment and does not grant implementation permission.

For implementation, authorise selected work through your existing workflow. It retains planning,
verification, review and delivery. Carry the accepted outcomes, decisions, evidence and remaining
questions in its existing task record rather than introducing another controller. Selected engineering
practices govern how code subject to the standards is implemented, verified and maintained within
that workflow. The selected [design methods](references/actions-and-methods/design.md#design-m05)
supply guidance where relevant. `apply-repo-standards` can carry selected provisions through the
execution workflow when repository instructions invoke it. Focused checks do not replace adopted required delivery checks.
Merge and other external actions follow that workflow's permissions.
