# Maintain the collection

Use Python 3.10 or later. No external packages, personal skills, or model calls are needed for the
mechanical packaging and reference checks. Run from the repository root:

```sh
python3 scripts/validate.py
python3 -m unittest tests/test_tools.py
```

The copyable secret-scanning integration tests in `tests/test_secret_scanning.py` exercise
disposable Git repositories and require Betterleaks (`>= 1.10.1 < 2.0.0`) on `PATH` or via
`BETTERLEAKS_BIN` (set `BETTERLEAKS_REQUIRED_VERSION=1.10.1` for exact release parity):

```sh
BETTERLEAKS_REQUIRED_VERSION=1.10.1 python3 -m unittest discover -s tests -v
```

The validator checks both skill entrypoints (`audit-codebase` and `audit-tests`), basic
name/description metadata, local Markdown references and fragments, and absence of private-workflow
dependencies. It reads files without following outward symlinks or fetching URLs. It does not
validate every platform's YAML schema, measure agent behavior, or prove that instructions produce
good decisions.

For changed instructions, compare the supported request, permission limits, governing requirement,
and expected result against the complete affected path using
[agent-instructions.md](audit-codebase/references/standards/agent-instructions.md) and
[skill-review.md](audit-codebase/references/skill-review.md). Keep mechanical validity, semantic
review, and observed agent behavior separate.

Preserve source attribution, requirement IDs (`AREA-R##`, `AREA-A##`), and clause conditions. A
changed procedure is a new source revision, not permission to update another repository's pinned
baseline. Review the actual diff and retain commands, results, inspected revision, and unresolved
limitations with your change.
