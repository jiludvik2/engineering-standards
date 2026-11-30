# Review skill instructions

Use available platform-native authoring guidance alongside these criteria when appropriate; these
criteria remain self-contained when no external authoring skill is installed. Judge instructions
against the user's accepted outcome and governing requirements—not a fixed template. Reviews stay
**read-only** (return findings without editing source, installing helpers, or publishing work);
helper instructions grant no extra permission, so inspect validator or probe side effects before
running them. Resolve installed links to their maintained source before any authorized edit, and
never modify vendor copies.

## Selection and inputs

- Does the name and description identify the intended task before the body is loaded?
- Can an agent distinguish supported requests from plausible near misses? Include positive and
  negative contexts only where the distinction changes selection.
- Are required inputs available before use, and does the skill explain how to obtain missing inputs
  or stop without inventing facts?
- Can another agent follow the skill without relying on the author's conversation history?

## Order and conditions

- Do prerequisites appear before dependent actions, directly or through clear references?
- Does a fragile sequence state its required order, and where several approaches work, give
  decision criteria rather than an arbitrary sequence?
- Do conditions name the trigger, action, and relevant exception, distinguishing required,
  conditional, and optional work?
- Does each default preserve user choices and explain when another path applies?
- Do examples agree with the rules and clarify a material distinction rather than becoming a rigid
  template?

## Language and references

- Does each instruction name the actor, action, and object where ambiguity would matter (no
  dangling pronouns, dense noun strings, or shifting terminology)?
- Do explicit conditions or precedence resolve contradictions across required resources?
- Is core guidance in the entrypoint, with a clear load trigger near each conditional reference?
- Does each shared rule have one maintained source instead of duplicated upstream prose?

## Actions and handoffs

- Does the skill distinguish an available action from user permission to take it (writes, installs,
  external calls, delegation, publication)?
- Are expected outputs and completion conditions observable, with stopping, failure, retry, and
  recovery instructions proportionate to impact?
- Does each handoff name the recipient, required context, next responsibility, and return trigger
  without silently starting unrelated work or expanding permissions?

## Evidence and findings

Separate package mechanics (valid frontmatter/links), walkthrough interpretation, and observed
runtime behavior. Tie each material finding to a location and concrete task, explain the wrong
decision or blocked outcome, and recommend a bounded fix. Label subjective judgments and missing
evidence; never report an unadopted guideline as a violated requirement.
