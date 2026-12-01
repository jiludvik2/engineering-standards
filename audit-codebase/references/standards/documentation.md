# Repository documentation

Apply within adopted or instructed scope; see [governance](../governance.md).

## Requirements

<a id="docs-r01"></a>
### DOCS-R01. Discoverable supported patterns
Supported implementations that protect an operation's rules are discoverable in existing guidance; superseded examples are removed or clearly identified within authorised scope.

<a id="docs-r02"></a>
### DOCS-R02. Usable repository guidance
A README or established entry point explains purpose and supported use and provides or links to prerequisites, setup, usage, and verification guidance in clear, consistent language. Concise linked guidance satisfies this—no fixed template, heading set, or per-directory README is required.

## Triggered actions

<a id="docs-a01"></a>
### DOCS-A01. Update and review affected repository documentation
When changing documentation or supported capabilities, entry points, prerequisites, commands, or behaviour, update and review affected guidance in the same change (before landing—not at intermediate commits). Write clearly and concretely, keeping prerequisites, usable commands, expected results, and consistent terminology aligned with observed behaviour.

**Shared review conditions** *(also apply to [AGENT-A01](agent-instructions.md#agent-a01))*:
- Minor factual/typo fixes need focused review of the affected passage, not a full authoring workflow.
- Keep assessment requests read-only; if a helper is unavailable, disclose the limit and apply criteria directly without installing helpers.

## Key mechanisms and assessment checks

- **Shipping README check:** At shipping entry (before final independent review, not per commit), compare the delivered PR diff against the README/entry point for changed capabilities, limits, prerequisites, commands, and links. Leave unchanged if unaffected; if edited after verification, refresh affected checks/review.
- **What usable guidance includes:** Purpose and limits; prerequisites, versions, config, and working directory *before* commands; default setup/run/verify sequence with expected outputs; relative internal links; one maintained source per shared fact.
- **Artifact defect vs. process evidence:** Incorrect instructions establish a defect; missing proof that an author invoked a helper does not. Finding one accurate example does not prove other advertised examples are current.

<a id="evidence-limits"></a>
### Documentation & instruction evidence limits

| Evidence | Establishes | Limit |
|---|---|---|
| Mechanical checks (link/syntax validators) | Structure, links, and identifiers match tool rules. | Does not prove accurate meaning or usability. |
| Semantic review / scenario walkthrough | Supported task, decisions, prerequisites, and handoffs trace cleanly against accepted outcomes. | Does not establish observed agent behaviour. |
| Bounded agent exercise | Observed agent followed the scenario under recorded inputs. | One run does not establish general reliability. |
