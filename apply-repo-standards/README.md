# Apply standards during a change

Use `apply-repo-standards` to keep a change aligned with the repository's accepted requirements.
It selects the relevant provisions, carries them into delegated work, and checks the affected
outcomes within your existing implementation or review workflow.

Its value is continuity: the selected source revision, scope, exceptions, and required checks
stay connected to the work. It adds no separate assessment, approval round, or task tracker.
The [engineering standards methodology](../audit-codebase/methodology.md) explains the wider approach.

## Install or use from the checkout

From this repository's root, with Python 3.10 or later:

```sh
python3 scripts/install.py --target /absolute/path/to/project/.agents/skills
```

The installer copies all four skills and their library. It refuses existing destinations.
Keep or back up an existing installation before replacing it. Installed copies work without
this checkout. Restart your agent session to refresh discovery. Installation does not adopt standards.

Without installation, ask the agent to read `apply-repo-standards/SKILL.md` from this checkout.
Use the skill invocation syntax supported by your agent. The examples below use `$skill-name`.

## Use it with implementation or review

Provide the change or review scope. The skill reads repository instructions and accepted policy
and resolves the selected standards at their recorded revision. When no shared standards are
adopted, it follows existing repository rules and task constraints.

For implementation:

> Use $apply-repo-standards while implementing the agreed job-completion repair. Preserve the
> accepted behavior, repository tools, and required checks. Carry relevant obligations into
> delegated implementation and review.

For a bounded review:

> Use $apply-repo-standards to review whether this change meets our selected standards. Check
> the affected callers and evidence. Keep the review read-only.

Expect relevant obligations to inform design choices, implementation, verification, and review.
Unmet obligations, unavailable sources, and uncertain results remain visible in the existing
work record or review result. A passing command alone does not prove the claimed behavior.

## Choose assessment or adoption separately

Use [audit-codebase](../audit-codebase/README.md) for a broader improvement assessment or expressly
requested policy selection. Use [audit-verification](../audit-verification/README.md) to assess
what existing checks establish. Ordinary implementation needs neither audit as a prerequisite.

This skill does not adopt standards, change policy or tools, add mandatory gates, or authorize
unrelated repairs. A read-only request remains read-only. Planning, permissions, review, and
delivery stay with your active workflow. See [the complete instructions](SKILL.md).
