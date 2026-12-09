# Use the standard Betterleaks baseline

[SETUP-R04](standards/setup.md#setup-r04) requires secret scanning in every profile. Use the
copyable [baseline directory](../assets/betterleaks/) with Betterleaks **1.10.1** (or compatible
local `1.x` releases `>= 1.10.1`). The TOML file sets `betterleaksMinVersion = "v1.10.1"` and
inherits all built-in rules from that baseline. Locally, `check-secrets.sh` accepts compatible
`1.x` releases `>= 1.10.1` so routine minor/patch updates do not break developer hooks while
`< 1.10.1` and `2.x+` upgrades fail closed until requalified. In CI, set
`BETTERLEAKS_REQUIRED_VERSION=1.10.1` alongside checksum-verified installation to enforce exact
release parity. The runner enforces full redaction, disabled provider validation, and failure on
errors. Inline `gitleaks:allow` and `betterleaks:allow` comments are ignored so suppressions remain
in reviewed configuration or finding-specific ignore files.

## Adopt in a repository

Copy the baseline directory intact to `.security/betterleaks/` and commit it. Record the standards
source commit with the repository's adoption policy. Install the pinned Betterleaks release through
the repository's approved installation method, verifying downloaded release checksums. The runner
never downloads tools. `BETTERLEAKS_BIN` may select the installed executable.

Run from the target checkout:

```sh
.security/betterleaks/check-secrets.sh staged
.security/betterleaks/check-secrets.sh history
```

`staged` checks the index before committing. `history` checks all reachable local Git history,
including credentials added and later removed. It requires at least one commit. It deliberately
covers more than the outgoing commits, avoiding special cases for first pushes and multiple refs.
At initial adoption, also scan tracked content that has not yet been committed with `staged`.
A history scan does not check unstaged or untracked files.

Run `history` as a blocking CI step after a full-history checkout, pinning the verified release via
`BETTERLEAKS_REQUIRED_VERSION=1.10.1` and checksum-verified installation with the shared configuration
and runner. Do not use a shallow checkout as proof of history coverage. This baseline does not
install CI or alter GitHub settings.

## Block local commits and pushes

After checking for existing hooks and preserving their behavior, arrange for the repository's
hook manager to call:

| Hook | Command from the repository root |
| --- | --- |
| `pre-commit` | `.security/betterleaks/check-secrets.sh staged` |
| `pre-push` | `.security/betterleaks/check-secrets.sh history` |

Propagate the command's nonzero exit status. Git does not activate hooks merely because their
source files are committed. Verify hook installation on every checkout; do not overwrite an
existing hook or change a global `core.hooksPath` silently. Hooks can be bypassed, so retain CI.
They protect the Git path, not file contents sent to an AI provider or another service.

## Review exceptions and updates

The shared baseline adds no suppressions. A repository may add a reviewed exception for a
confirmed false positive, constrained to the relevant rule, exact path, and exact example value.
Record the reason beside the exception. Use finding-specific ignore entries when appropriate.
Do not disable the generic-password rule or exclude entire test or documentation directories.
Do not baseline a genuine leaked credential as a false positive.

Keep the baseline and repository-specific exceptions in one explicit configuration; the runner
does not auto-load another config. Check that local and CI copies match the adopted source and
review any deviation. On a baseline minimum or CI pin update, update `betterleaksMinVersion`,
`check-secrets.sh`, and CI checksums together and requalify inherited rules and exceptions.
Major (`2.x+`) upgrades block automatically until requalified.

## Verify an integration

Use a disposable repository and synthetic credentials. Confirm clean input passes, staged secrets
block commits, and a secret committed then removed still blocks a push or CI history check.
Confirm missing tooling, wrong versions and invalid configuration block execution. Check that
output redacts the synthetic secret and that exceptions preserve detection outside their scope.
Never push synthetic leak fixtures to a real remote to test rejection.

The baseline's local integration tests use an already installed binary:

```sh
BETTERLEAKS_BIN=/path/to/betterleaks BETTERLEAKS_REQUIRED_VERSION=1.10.1 python3 -m unittest \
  discover -s tests -p 'test_secret_scanning.py' -v
```

See the [pinned upstream configuration reference](https://github.com/betterleaks/betterleaks/blob/v1.10.1/docs/config.md)
for exception syntax. Detection has false negatives; this check does not establish safe runtime
logging, file permissions, or protection of credentials outside the scanned Git content.
