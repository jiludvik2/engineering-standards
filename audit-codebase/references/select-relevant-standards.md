# Select relevant standards

Fast task router for the standards bundled with `audit-codebase`. For ordinary implementation, read
this selector directly without invoking the assessment skill.

## Applicability

Repository `AGENTS.md` (or an explicit task instruction) defines which standards, source revision,
component scope, exceptions, and transitions apply. **Installing, reading, or assessing this library
does not adopt it.** Preserve existing repository tools, checks, and archive exclusions; follow the
recorded source revision rather than substituting the installed latest copy.

For detailed multi-component rules, artifact-role boundaries (subjects vs. evaluation fixtures and
archived-code execution prohibitions), identifier governance, and migration provenance
([legacy-ids.md](legacy-ids.md)), see
[applicability and governance](applicability-and-governance.md).

## Reference types

- `AREA-R##`: required property on the supported system (conditions remain binding when cited alone).
- `AREA-A##`: conditional contributor action (applies only when its stated trigger occurs).
- `AREA-M##`: descriptive mechanism or assessment method (advice, not an independent obligation).

## Practice applicability

Apply an action (`AREA-A##`) only when its stated task/trigger occurs within adopted or explicitly
instructed scope. Actions authorize no new required gates, tool migrations, or extra review rounds;
the active workflow owns planning, permissions, review, and delivery.

## Development-default conditions

New-repository setup and stack defaults (`SETUP`, `PY`, `JS`, `REACT`) apply **only** when
explicitly adopted or instructed, retaining their language, purpose, spike, and production
conditions. Existing repositories keep established tools unless adoption is requested. Contributor
actions: [SETUP-A01](actions-and-methods/setup.md#setup-a01) (setup) and
[SETUP-A02](actions-and-methods/setup.md#setup-a02) (promotion to production).

## Requirement areas

| Subject | Required properties |
|---|---|
| Design and enforceable boundaries | [DESIGN](requirements/design.md) |
| Domain operations and valid values | [DOMAIN](requirements/domain.md) |
| Persistence and recovery | [DATA](requirements/data.md) |
| Component communication | [COMM](requirements/communication.md) |
| Verification (general evidence, scope, CI gates) | [VERIFY](requirements/verification.md) |
| Runtime operation and observability | [OPS](requirements/operations.md) |
| Repository documentation | [DOCS](requirements/documentation.md) |
| Agent instructions | [AGENT](requirements/agent-instructions.md) |
| Repository setup and dependency safeguards | [SETUP](requirements/setup.md) |
| Python / JavaScript / React (opt-in stack defaults) | [PY](requirements/technology.md#python) · [JS](requirements/technology.md#javascript) · [REACT](requirements/technology.md#react) |

## Select components and technology

Establish each component's purpose, lifecycle (`spike` / `production` / `promotion`), and technology
tag (`technology-neutral`, `python`, `javascript`, `react`) before selecting language or framework
rules. Read technology-neutral groups plus matching technology groups; do not infer tools from an
unrelated language group.

| Component or condition | Requirement groups |
|---|---|
| `technology-neutral` | [Relevant area properties](#requirement-areas) |
| Adopted new-repository baseline (incl. spike) | [SETUP start](requirements/setup.md#start-a-new-repository), [VERIFY-R06](requirements/verification.md#verify-r06), applicable language groups |
| New-repository production or spike promotion | [Development defaults](#development-default-conditions), [domain production](requirements/domain.md#prepare-production-code-in-a-new-repository), [setup production](requirements/setup.md#prepare-production-code-in-a-new-repository), [operations](requirements/operations.md#prepare-production-code-in-a-new-repository), [Python](requirements/technology.md#python-production-checking) / [React](requirements/technology.md#react-production-checking) checks, [promotion](actions-and-methods/setup.md#create-or-promote-a-repository) |
| New frontend (before framework choice) | [REACT-R07](requirements/technology.md#react-r07), conditional [REACT-R08](requirements/technology.md#react-r08) |
| Python web API (adopted setup) | [PY-R07..R10](requirements/technology.md#python-web-apis) |
| `python` / `javascript` / `react` | [Python](requirements/technology.md#python) · [JavaScript](requirements/technology.md#javascript) · [React](requirements/technology.md#react) |
| New-repo browser, collection, or DB choice | [Browser/collection](requirements/setup.md#select-tools-for-a-new-repository), [database](requirements/data.md#select-tools-for-a-new-repository) |

## Find guidance for the task

Select every matching row within adopted or instructed scope; locate linked headings and read only
needed sections with their enclosing applicability (do not recursively load every citation). Before
delivery, load applicable [Verify and deliver](actions-and-methods/verification.md#verify-and-deliver)
actions and preserve repository-wide checks.

| Task or trigger | Requirements and actions | Methods |
|---|---|---|
| Assess compliance or run a broad standards/codebase audit | [Assessment workflow](../SKILL.md#1-establish-scope-and-standards) with selected area requirements and setup groups | Relevant concern rows below + [structural improvements](actions-and-methods/design.md#design-m01) |
| Implement or change safeguards | [Safeguard actions](actions-and-methods/verification.md#implement-or-change-safeguards), [DATA-A01](actions-and-methods/data.md#verify-persistence-guarantees) | Relevant concern rows below |
| Business operation or its callers | [Operation ownership](requirements/domain.md#operation-ownership), [safeguards](actions-and-methods/verification.md#implement-or-change-safeguards), [DATA-A01](actions-and-methods/data.md#verify-persistence-guarantees) | [DOMAIN-M01](actions-and-methods/domain.md#domain-m01) |
| Domain values, validation, or states | [Domain values](requirements/domain.md#domain-values-and-validation), [DATA-R04](requirements/data.md#data-r04), [safeguards](actions-and-methods/verification.md#implement-or-change-safeguards) | [DOMAIN-M03](actions-and-methods/domain.md#domain-m03) |
| Module responsibilities, public interfaces, or dependencies | [Operation ownership](requirements/domain.md#operation-ownership), [VERIFY-R01](requirements/verification.md#verify-r01), [DESIGN-R02](requirements/design.md#design-r02), [structural/enforcement](actions-and-methods/design.md#compare-structural-alternatives-and-enforce-constraints), [recurring mistakes](actions-and-methods/design.md#assess-recurring-mistakes), [protection obligations](actions-and-methods/verification.md#preserve-protection-and-review-obligations), [DESIGN-A03](actions-and-methods/design.md#design-a03) | [DESIGN-M05](actions-and-methods/design.md#design-m05), [DESIGN-M02](actions-and-methods/design.md#design-m02), [DESIGN-M03](actions-and-methods/design.md#design-m03) |
| Stored state, concurrency, or retries | [Persistent updates](requirements/data.md#persistent-updates), [retries](requirements/data.md#retries-and-duplicate-handling), [COMM-R01](requirements/communication.md#comm-r01), [DATA-A01](actions-and-methods/data.md#verify-persistence-guarantees) | [DATA-M01](actions-and-methods/data.md#data-m01) (optional: [complete-a-job](examples/complete-a-job.md)) |
| Migrations, upgrades, or rollback | [DATA-R06](requirements/data.md#data-r06), [safeguards](actions-and-methods/verification.md#implement-or-change-safeguards), [DATA-A01](actions-and-methods/data.md#verify-persistence-guarantees) | [DATA-M04](actions-and-methods/data.md#data-m04) |
| Recovery of important persistent data | [DATA-R07](requirements/data.md#data-r07), [safeguards](actions-and-methods/verification.md#implement-or-change-safeguards), [DATA-A01](actions-and-methods/data.md#verify-persistence-guarantees) | [DATA-M06](actions-and-methods/data.md#data-m06) |
| Unattended production work / alerting | [OPS-R02](requirements/operations.md#ops-r02), [OPS-R01](requirements/operations.md#ops-r01), [safeguards](actions-and-methods/verification.md#implement-or-change-safeguards) | [OPS-M03](actions-and-methods/operations.md#ops-m03) |
| Component communication, protocols, or version compatibility | [COMM-R02..R03](requirements/communication.md#communication-contracts), [retries](requirements/data.md#retries-and-duplicate-handling), [COMM-R01](requirements/communication.md#comm-r01), [VERIFY-R04](requirements/verification.md#verify-r04), [VERIFY-R12](requirements/verification.md#verify-r12), [OPS-R01](requirements/operations.md#ops-r01), [VERIFY-A03](actions-and-methods/verification.md#verify-a03), [VERIFY-A04](actions-and-methods/verification.md#verify-a04) | [Component communication](actions-and-methods/communication.md) |
| Automated safeguards, checker config, wrappers, or dependency rules | [Check scope](requirements/verification.md#check-scope-and-credibility), [VERIFY-R06](requirements/verification.md#verify-r06), [VERIFY-R10](requirements/verification.md#verify-r10), [DESIGN-R02](requirements/design.md#design-r02), [safeguards](actions-and-methods/verification.md#implement-or-change-safeguards) | [VERIFY-M01](actions-and-methods/verification.md#verify-m01), [VERIFY-M02](actions-and-methods/verification.md#verify-m02), [VERIFY-M03](actions-and-methods/verification.md#verify-m03), [PY-M02](actions-and-methods/technology.md#py-m02), [REACT-M02](actions-and-methods/technology.md#react-m02), [DESIGN-M02](actions-and-methods/design.md#design-m02) (optional: [Python env](examples/submit-order-in-python.md#configure-the-example-environment)) |
| Dependency declarations or lockfiles | [SETUP-R01](requirements/setup.md#setup-r01), [SETUP-R02](requirements/setup.md#setup-r02), [SETUP-R05](requirements/setup.md#setup-r05), [safeguards](actions-and-methods/verification.md#implement-or-change-safeguards) | [SETUP-M01](actions-and-methods/setup.md#setup-m01) |
| Source-control credential safeguards | [SETUP-R04](requirements/setup.md#setup-r04), [safeguards](actions-and-methods/verification.md#implement-or-change-safeguards) | [SETUP-M02](actions-and-methods/setup.md#setup-m02) |
| CI gate or branch-protection settings | [CI enforcement](requirements/verification.md#ci-and-merge-enforcement), [VERIFY-A08](actions-and-methods/verification.md#introduce-change-or-audit-gates) | [VERIFY-M03](actions-and-methods/verification.md#verify-m03) |
| Verify changed behavior through consumer interface | [Verification facilities](requirements/verification.md#verification-facilities), [diagnostics](requirements/operations.md#runtime-diagnostics-and-detection), [VERIFY-A10](actions-and-methods/verification.md#verify-a10) | [VERIFY-M05](actions-and-methods/verification.md#verify-m05), [VERIFY-M06](actions-and-methods/verification.md#verify-m06) |
| Assess existing verification facilities or diagnostics | [Verification facilities](requirements/verification.md#verification-facilities), [diagnostics](requirements/operations.md#runtime-diagnostics-and-detection) (assessment alone does not trigger `VERIFY-A10`) | [VERIFY-M05](actions-and-methods/verification.md#verify-m05), [OPS-M02](actions-and-methods/operations.md#ops-m02), [OPS-M03](actions-and-methods/operations.md#ops-m03) |
| Deliver an implemented change | [Verify and deliver (VERIFY-A09..A12)](actions-and-methods/verification.md#verify-and-deliver) | [VERIFY-M01](actions-and-methods/verification.md#verify-m01) |
| Report results or retain existing evidence | [VERIFY-A11](actions-and-methods/verification.md#verify-a11), [VERIFY-A12](actions-and-methods/verification.md#verify-a12) | [VERIFY-M01](actions-and-methods/verification.md#verify-m01) |
| Ship a change | [DOCS-A01](actions-and-methods/documentation.md#docs-a01), [AGENT-A01](actions-and-methods/agent-instructions.md#agent-a01), [delivery](actions-and-methods/verification.md#verify-and-deliver) | [DOCS-M01](actions-and-methods/documentation.md#docs-m01) |
| Choose among safeguards or assess structural weakness | Relevant area requirements, [structural/enforcement](actions-and-methods/design.md#compare-structural-alternatives-and-enforce-constraints), [recurring mistakes](actions-and-methods/design.md#assess-recurring-mistakes), [protection obligations](actions-and-methods/verification.md#preserve-protection-and-review-obligations) | [DESIGN-M03](actions-and-methods/design.md#design-m03), [DESIGN-M01](actions-and-methods/design.md#design-m01) |
| Consequential structural change, consolidation, or review response | [DESIGN-A02](actions-and-methods/design.md#design-a02), [DESIGN-A01](actions-and-methods/design.md#design-a01), [VERIFY-A06..A07](actions-and-methods/verification.md#preserve-protection-and-review-obligations) | [DESIGN-M06](actions-and-methods/design.md#design-m06) |
| Repository documentation or README | [DOCS](requirements/documentation.md), [DOCS-A01](actions-and-methods/documentation.md#docs-a01) | [DOCS-M02](actions-and-methods/documentation.md#docs-m02), [DOCS-M03](actions-and-methods/documentation.md#docs-m03), [write clear findings](actions-and-methods/documentation.md#write-clear-findings) |
| Agent instructions or skills | [AGENT](requirements/agent-instructions.md), [AGENT-A01](actions-and-methods/agent-instructions.md#agent-a01) | [AGENT-M02](actions-and-methods/agent-instructions.md#agent-m02), [AGENT-M01](actions-and-methods/agent-instructions.md#agent-m01), [skill-review.md](skill-review.md) (with available native skill guidance when appropriate) |
| Create/promote a new repository or spike | [Setup/promotion](actions-and-methods/setup.md#create-or-promote-a-repository), [development defaults](#development-default-conditions) | [PY-M01](actions-and-methods/technology.md#py-m01), [REACT-M01](actions-and-methods/technology.md#react-m01), [SETUP-M01](actions-and-methods/setup.md#setup-m01) |
