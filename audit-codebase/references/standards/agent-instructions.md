# Agent instructions

Apply within adopted or instructed scope; see [governance](../governance.md).

## Requirements

<a id="agent-r01"></a>
### AGENT-R01. Usable agent instructions
Skills and agent instructions clearly state applicability, required inputs, permitted actions, material decisions, expected outputs, and completion conditions in precise, consistent language. Prerequisites appear before dependent actions (directly or via clear references); required, conditional, and optional work are distinct; explicit conditions or precedence resolve apparent conflicts; handoffs name the recipient, passed context, and next responsibility; and another agent can follow them without unavailable conversation history. Keep repository instruction files (`AGENTS.md`, `CLAUDE.md`) concise via linked detail and portable without hardcoded user-home paths; no fixed template or hard byte limit is prescribed.

## Triggered actions

<a id="agent-a01"></a>
### AGENT-A01. Update and review affected agent instructions
When changing agent instructions or their supported usage, update and review affected instructions and required references in the same change (applying the [shared review conditions](documentation.md#docs-a01)). For skill creation, updates, or reviews, use available native skill-authoring guidance when appropriate alongside [skill-review.md](../skill-review.md) in one workflow, keeping prose concise and concrete. Related README updates follow [DOCS-A01](documentation.md#docs-a01).

## Key mechanisms and assessment checks

- **Environment as source of truth & pruning:** Treat live config files, manifest scripts, directory layout, and CLI `--help` output as the source of truth—cache only unwritten conventions, rationale, and gotchas no config confesses. Flag stale caches and no-op sediment that restate default model behavior without changing outcomes.
- **Authoring & review:** Name actor, trigger, action, and object; link conditional detail where its condition arises rather than forcing recursive reads; keep package mechanics and validation with native skill-authoring guidance. Keep standalone skill reviews strictly read-only (never run init/metadata-generation/install helpers).
- **Evidence proportional to uncertainty:** Apply the [documentation evidence table](documentation.md#evidence-limits) and [VERIFY-A09](verification.md#verify-a09). Use a realistic scenario walkthrough for material workflow changes; run a bounded fresh-agent exercise pre-merge only when consequential uncertainty remains and execution is authorised. Invoking a skill alone does not prove its instructions worked.
