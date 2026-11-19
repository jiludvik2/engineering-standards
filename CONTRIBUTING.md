# Maintain the collection

Use Python 3.10 or later. No external packages, personal skills or model calls are needed for the
mechanical checks. Run from the repository root:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests
```

The validator checks the four entrypoints, basic name/description metadata, local Markdown
references and fragments, and absence of retired personal-workflow dependencies. It reads files
without following outward symlinks or fetching URLs. It does not validate every platform's YAML
schema, measure agent behavior, or prove that instructions produce good decisions.

For changed instructions, compare the supported request, permission limits, governing requirement
and expected result against the complete affected path. Use the local
[instruction review criteria](audit-codebase/references/actions-and-methods/agent-instructions.md#agent-m01).
Keep mechanical validity, semantic review and observed agent behavior separate.

For test-audit changes, select relevant [behavioral cases](audit-tests/tests/behavioral-cases.md).
These are scenario descriptions, not executed tests. Use a bounded agent exercise only when a
material uncertainty warrants it and the user authorizes its effects. Run such exercises in a
disposable workspace, preserving read-only boundaries and existing checking policy.

Preserve source attribution, requirement IDs and clause conditions. A changed procedure is a new
source revision, not permission to update another repository's pinned baseline. Review the actual
diff and retain commands, results, inspected revision and unresolved limitations with your change.
