# Update repository standards

Use this procedure only when the user expressly requests creation or maintenance of local standards
policy. Keep the active lead's planning, Git, verification and delivery workflow. The assessment
operation remains read-only. Limit edits to the requested local policy and directly related
instructions or documentation.

Confirm the selection and evidence before editing policy. Then record the authorised decision and
verify its references and claims. These stages support policy-only and combined requests.

## 1. Confirm selection and evidence

Read applicable instructions, the existing repository `AGENTS.md`, referenced accepted policy and
relevant shared sources. Resolve symlinks and preserve archive exclusions. Reuse the repository's
policy structure and maintained shared library. Do not require a new filename, table or registry.

Establish permission to edit and identify the substantive scope or adoption decision. The user may provide
an accepted selection or delegate preparation of a bounded proposal, such as selecting applicable
requirements for a named component while preserving its tools. Explain the proposed choices and use
the [confirmation step](#confirm-proposed-adoption) before recording a new adoption. Continue independent
accepted edits without another permission round.

A local decision may exclude an artifact role or activity without adopting any shared requirements.
Record that standalone decision in `AGENTS.md` or its referenced policy, including its scope and
conditions. Distinguish exclusion from conformance, adoption proposals, or maintainability assessment
from any separate limits on inspection or execution. Do not infer positive adoption for other code.
Use the selection details below only when shared requirements are actually selected.

Distinguish recording an accepted selection from choosing a new baseline. Reuse adequate assessment
after checking its source revisions, repository behaviour, component scope, decisions and material
limits. Refresh only material changes or gaps in that evidence. Recording an adequately assessed accepted selection
needs neither a new audit nor another approval round. A narrow selection does not require a broader
audit merely to record it, and narrow evidence cannot justify a new repository-wide baseline.

When the policy decision genuinely needs further assessment, use the relevant steps of the
[assessment workflow](../SKILL.md#1-establish-scope-and-standards). A new broad baseline follows its
[assessment assignment](../SKILL.md#assign-the-assessment) and complete comparison of supported
baseline candidates and material gaps. Do not choose only convenient existing controls or assume
unsupported requirements are too costly. Missing material coverage remains unfinished assessment.
Return here with the evidence and confirmed decisions. Do not repeat the assessment or
create a second report merely to record them.

Select and record only confirmed choices. Existing support does not adopt
a requirement automatically. Unsupported requirements may be selected with an explicitly agreed
transition or exception; record missing controls honestly, and do not waive existing obligations.
A combined request may assess and then author authorised policy after confirmation, without a
duplicate report. Assessment recommendations alone do not authorise adoption.

### Confirm proposed adoption

After presenting recommendations for new or revised local standards adoption, ask the user to confirm
the concrete selection before recording it. Summarise the proposed requirement IDs and source revision,
component and activity scope, exceptions, transitions, and material unresolved controls or evidence.
Use the preceding assessment for benefits, costs and alternatives rather than repeating the report.
Ask whether to accept the selection, accept a subset, or revise it. Wait for an explicit reply.

Delegating selection, requesting policy updates, or asking for autonomous implementation does not
confirm the resulting proposal. Until confirmed, do not write that adoption into `AGENTS.md` or its
referenced policy, treat it as binding, or implement changes solely to satisfy those new obligations.
Continue independent work already authorised under existing requirements. Confirmation of adoption
does not itself grant permission for policy edits, tool migrations or implementation.

Record only the confirmed selection. If a reply leaves a consequential choice unclear, clarify that
choice before dependent edits. Present material changes to the confirmed selection for confirmation
again. Unchanged accepted choices need no new approval. Recording an exact selection already confirmed
by the user, or maintaining its references without changing adoption, does not repeat this gate.

### Locate the portable source

The [standards selector](select-relevant-standards.md) supplies the bundled candidates and their applicability. A global or
repository-local installation carries this whole skill directory, including its references. Honour
accepted external sources. Installation and assessment do not select a baseline.

For an accepted bundle selection, discover the installation used by the consuming repository from
its accepted policy, runtime skill location, or installation configuration. Honour an explicitly
selected source before defaults. Determine whether that location is global, repository-local, or
a directly used source checkout. Do not assume the repository contains `.agents/skills/` because
the skill is installed globally. Policy authoring does not install or relocate the skill.

Resolve installation symlinks to identify the maintained source. Verify the selected files against
the accepted source revision, including material local modifications. A checkout's `HEAD` alone
does not establish that its files match that revision. For a copied bundle, use available source
metadata or compare its files with the retrievable selected revision. Report unavailable identity
checks without inventing a revision or substituting a newer installation.

## 2. Record and verify policy

Record the discovered installation or source locator, selected requirement IDs and owning paths,
and retrievable source revision in repository `AGENTS.md` or accepted policy. State any verification
limits. A moving installation symlink is a location, not a revision pin. This bundle provides no
version manager or immutable-link facility. Keep the selected revision retrievable through existing
source-control practice.

Edit `AGENTS.md` directly or its clearly referenced accepted policy. Keep local instructions sufficient
to locate the selection and determine when it applies. For selected shared requirements, record:

- Exact requirement IDs where the source defines them, plus the source document and a retrievable,
  pinned revision. Where the source has no IDs, use precise clause references without inventing IDs.
- Applicability to repository components and activities, retaining language, purpose, spike,
  production and other source conditions where relevant.
- The selected controls and links to existing checking commands, configuration or procedures that
  provide them. Distinguish required controls from those actually implemented and verified.
- Accepted exceptions and transitions, their rationale, and any conditions that end or limit them.

Reference the shared requirements rather than copying their global prose into the repository.
Repository-specific original rules are legitimate when the accepted decision calls for them.
Write those rules locally, identify their scope, and do not give them invented shared requirement IDs.
Keep shared requirements in their maintained library. Do not edit global standards as part of this work.

Before making claims that depend on the selected pinned source, read that source. If it cannot be retrieved,
state which dependent policy details or conclusions remain unverified and continue independent work.
Do not substitute the installed latest copy. Record an accepted pin without claiming its contents
were checked when they were unavailable. Missing revision or scope metadata in existing policy does
not cancel obligations. Clarify material uncertainty rather than silently resetting adoption.

Preserve existing requirements unless the user confirms their revision. Adopted rules
apply within their conditions without a discretionary per-change opt-out. An authorized relaxation,
replacement or exception is valid with a recorded rationale and agreed scope or transition. Do not
silently weaken policy to manufacture compliance or rewrite an earlier assessment as if the new rule
had applied then.

When a selected control is missing or unverified, record the enforcement or evidence gap in the existing
assessment or backlog, if that record is authorized. Otherwise report the gap in the response. Do not
create a duplicate registry, claim compliance from policy text, or implement the missing checker here.
Tool or framework changes, required-check configuration, installations, code repairs and implementation
briefs remain separate work under the lead's permissions.

### Write references for the installed location

For a repository-local installation, write links relative to the document containing them. A root
`AGENTS.md` can link to `.agents/skills/audit-codebase/references/select-relevant-standards.md`; a policy under `docs/`
needs `../.agents/skills/audit-codebase/references/select-relevant-standards.md`. Verify the actual paths before use.

For a global installation, record its discovered root as an agent-readable path and resolve
requirement paths beneath it. This fragment illustrates global paths:

```markdown
Standards root: `~/.agents/skills/audit-codebase/references/`.
Expand `~` to the current user's home directory before opening files.
Start with `select-relevant-standards.md`. Selected requirements are DOMAIN-R01 and DOMAIN-R02
in `requirements/domain.md`, within the scope recorded below.
```

Use that example only when discovery confirms that global location. Markdown links do not
reliably expand `~` or shell variables. Use an absolute destination when a clickable global link
is needed, or keep the explicit root and relative paths above. Preserve the logical installation
path as the locator when resolving its symlink would expose a machine-specific checkout path.

The local policy should direct ordinary implementation to the selected revision's
`audit-codebase/references/select-relevant-standards.md`, then the routed requirements, work procedures, and concern
sections. It should not require invoking an assessment for ordinary coding. New-repository selections
retain language, purpose, spike, and production conditions. Load applicable production requirements
before promoting a new spike under the accepted transition.

### Verify and report the policy change

Inspect the actual diff against the confirmed scope decision and selection. Check
references from the consuming `AGENTS.md` through any policy file to the discovered standards root,
selector, and selected documents or anchors. Resolve relative links from each containing document and
expand home paths explicitly. Confirm that the selected source files match the recorded revision
where available. Keep a missing source or revision mismatch explicit rather than silently changing
adoption. Check that scope and exceptions are clear and that the policy links from `AGENTS.md`.
Confirm that shared requirement prose was not copied and unrelated rules were preserved.
Check that required controls are not presented as implemented or verified without evidence.
Run existing checks relevant to the edited policy within the permitted scope. Report blocked gates and source gaps.

Return a concise account of the changed scope or selection, applicability, and any exceptions or
transitions. Include the pinned revision and controls when shared requirements are selected. State
material limits and outstanding enforcement work. Retain the existing assessment's historical basis.
Return control to the active lead for authorized delivery and any
separately requested implementation. Policy authoring does not require an implementation brief or
another approval round for decisions already confirmed.
