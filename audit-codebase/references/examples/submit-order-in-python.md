# Build an order-submission example

We will build a nonproduction CLI that submits an order through one owning operation.
The entry point receives a submission callable, while application setup keeps the store with that operation.

Use this optional example with the [standards selector](../select-relevant-standards.md#find-guidance-for-the-task).
It implements selected protections from [DOMAIN-R01](../requirements/domain.md#domain-r01), [DOMAIN-R04](../requirements/domain.md#domain-r04), and [DESIGN-R01](../requirements/design.md#design-r01).
Its layout and contracts are example choices, not additional standards.
For production code, meet the other applicable [development defaults](../select-relevant-standards.md#development-default-conditions).

## Find the relevant section

To adapt one mechanism, open the relevant section:

- [ID parsing and state types](#order-states).
- [Submission operation and callable interface](#submission-operation).
- [CLI caller](#cli-entry-point).
- [Dependency binding in bootstrap](#dependency-binding).
- [Type and import-check configuration](#configure-the-example-environment).
- [Verification command](#add-a-verification-entry-point) and [rejection probes](#confirm-that-the-safeguards-reject-mistakes).

Read the code without creating a demonstration project when that is sufficient for your task.
To run the complete demonstration, start with [the isolated-directory setup](#prepare-an-empty-example-directory) and follow the sections in order.
After consulting or running the example, [return to the repository task](#return-to-the-repository-task).

## Prepare an empty example directory

Use Python 3.11 or later and an installed uv command.
Create an empty directory for this example, outside an existing project, and open a terminal there.
Keep all commands below in that directory.
Do not replace an existing repository's package manager, backend, runner, or check scope with these files.

## Create the application

Create an empty `src/shop/__init__.py`, then add the following modules.
Each CLI invocation starts with a fresh in-memory order. This example does not persist data between invocations.

<a id="order-states"></a>

### src/shop/domain.py

```python
from dataclasses import dataclass
from typing import NewType, TypeAlias


OrderId = NewType("OrderId", int)


def parse_order_id(raw: object) -> OrderId:
	if not isinstance(raw, int) or isinstance(raw, bool):
		raise ValueError("Order ID must be an integer")
	if raw <= 0:
		raise ValueError("Order ID must be positive")
	return OrderId(raw)


@dataclass(frozen=True)
class DraftOrder:
	id: OrderId
	items: tuple[str, ...]


@dataclass(frozen=True)
class SubmittedOrder:
	id: OrderId
	items: tuple[str, ...]

	def __post_init__(self) -> None:
		if not self.items:
			raise ValueError("An order needs at least one item")


Order: TypeAlias = DraftOrder | SubmittedOrder


def submit(order: DraftOrder) -> SubmittedOrder:
	return SubmittedOrder(id=order.id, items=order.items)
```

<a id="submission-operation"></a>

### src/shop/application.py

```python
from typing import Protocol, assert_never

from shop.domain import DraftOrder, Order, OrderId, SubmittedOrder, submit


class OrderStore(Protocol):
	def get(self, order_id: OrderId) -> Order | None: ...

	def save(self, order: Order) -> None: ...


class SubmitOrder(Protocol):
	def __call__(self, order_id: OrderId) -> SubmittedOrder: ...


def submit_order(order_id: OrderId, orders: OrderStore) -> SubmittedOrder:
	order = orders.get(order_id)
	if order is None:
		raise LookupError(f"Order {order_id} does not exist")
	if isinstance(order, DraftOrder):
		submitted = submit(order)
		orders.save(submitted)
		return submitted
	if isinstance(order, SubmittedOrder):
		raise ValueError("The order has already been submitted")
	assert_never(order)
```

### src/shop/adapters.py

```python
from collections.abc import Iterable

from shop.domain import Order, OrderId


class MemoryOrders:
	def __init__(self, initial: Iterable[Order] = ()) -> None:
		self._orders = {order.id: order for order in initial}

	def get(self, order_id: OrderId) -> Order | None:
		return self._orders.get(order_id)

	def save(self, order: Order) -> None:
		self._orders[order.id] = order
```

<a id="cli-entry-point"></a>

### src/shop/entrypoints.py

```python
from collections.abc import Sequence
import sys

from shop.application import SubmitOrder
from shop.domain import parse_order_id


def run(argv: Sequence[str], submit: SubmitOrder) -> int:
	if len(argv) != 1:
		print(
			"Usage: python -m shop.bootstrap ORDER_ID",
			file=sys.stderr,
		)
		return 2
	try:
		order_id = parse_order_id(int(argv[0]))
		order = submit(order_id)
	except (ValueError, LookupError) as exc:
		print(str(exc), file=sys.stderr)
		return 2

	print(f"Submitted order {order.id}")
	return 0
```

<a id="dependency-binding"></a>

### src/shop/bootstrap.py

```python
import sys

from shop.adapters import MemoryOrders
from shop.application import OrderStore, SubmitOrder, submit_order
from shop.domain import DraftOrder, OrderId, SubmittedOrder
from shop.entrypoints import run


def main() -> int:
	orders: OrderStore = MemoryOrders(
		[DraftOrder(id=OrderId(1), items=("example item",))]
	)

	def submit(order_id: OrderId) -> SubmittedOrder:
		return submit_order(order_id, orders)

	submit_operation: SubmitOrder = submit
	return run(sys.argv[1:], submit_operation)


if __name__ == "__main__":
	raise SystemExit(main())
```

The domain enforces the nonempty-order rule. The application rejects repeated submission and saves the new state.
Bootstrap binds the store to `submit_order()` and passes a `SubmitOrder` callable to the CLI.
The CLI receives no `save()` method. Python conventions and static checks are not a security boundary.

## Configure the example environment

Create `pyproject.toml` with this complete example configuration. The `[tool.importlinter]` and `[[tool.importlinter.contracts]]` sections define the import restriction.

```toml
[project]
name = "python-order-submission-example"
version = "0.1.0"
requires-python = ">=3.11"

[dependency-groups]
dev = [
    "mypy==2.4.1",
    "import-linter==2.15",
    "ruff==0.17.3",
]

[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
where = ["src"]
namespaces = false

[tool.mypy]
python_version = "3.11"
files = ["src/shop"]
strict = true
disallow_any_unimported = true
warn_unreachable = true
enable_error_code = ["ignore-without-code", "exhaustive-match"]

[tool.ruff]
target-version = "py311"

[tool.ruff.lint]
select = ["E4", "E7", "E9", "F"]

[tool.ruff.format]
indent-style = "tab"

[tool.importlinter]
root_package = "shop"

[[tool.importlinter.contracts]]
name = "Dependencies point toward business logic"
type = "layers"
containers = ["shop"]
layers = [
    "bootstrap",
    "entrypoints | adapters",
    "application",
    "domain",
]
exhaustive = true
```

The layer contract keeps entry points and adapters independent and rejects dependencies pointing out of the domain.
It also rejects unclassified immediate modules under `shop`.
This internal contract does not forbid external frameworks by itself.
Use a separate external-dependency contract where needed, as described in [dependency checks](../actions-and-methods/design.md#design-m02).

The Ruff indentation setting keeps the extracted Python blocks consistent with this document.
Use a real repository's established formatting policy when applying the example there.

## Add a verification entry point

For this empty example, create `scripts/check.py`:

```python
from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(sys.executable).parent
IMPORT_LINTER = SCRIPTS / ("lint-imports.exe" if os.name == "nt" else "lint-imports")
COMMANDS = [
	[sys.executable, "-m", "mypy", "--config-file", "pyproject.toml"],
	[str(IMPORT_LINTER), "--config", "pyproject.toml"],
	[sys.executable, "-m", "ruff", "check", "src", "scripts"],
	[sys.executable, "-m", "ruff", "format", "--check", "src", "scripts"],
]


def main() -> int:
	for command in COMMANDS:
		print(f"Running: {' '.join(command)}", flush=True)
		try:
			result = subprocess.run(command, cwd=ROOT, check=False)
		except OSError as exc:
			print(f"Could not run verification: {exc}", file=sys.stderr)
			return 1
		if result.returncode != 0:
			return 1
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
```

This command checks types, imports, lint, and formatting. It does not install dependencies or rewrite source.
In an existing repository, add applicable checks to its established runner instead of creating a competing command.
Choose approved active paths, preserve required coverage, and apply the user's archive rules before copying a command.

## Install and run

Create the locked environment:

```sh
uv sync
```

Keep the generated `uv.lock` with the example if you retain it in a repository.
Use the locked environment for checks and execution:

```sh
uv run --locked python scripts/check.py
uv run --locked python -m shop.bootstrap 1
```

The check command must return 0. The CLI must print `Submitted order 1` and return 0.
Run these failure cases separately:

```sh
uv run --locked python -m shop.bootstrap invalid
uv run --locked python -m shop.bootstrap 999
```

Each command must return 2. The first command reports invalid integer input. The second reports that order 999 does not exist.
A new process resets the demonstration store, so another CLI invocation is not a repeated-submission test.
To exercise that rule, invoke the same bound operation twice against one `MemoryOrders` instance.
The second invocation must raise the already-submitted error.

## Confirm that the safeguards reject mistakes

Temporarily introduce each violation separately. Run the check command and confirm the stated rejection, then restore the valid source:

- In `entrypoints.run()`, call `submit.save(None)`. Mypy must reject the missing attribute.
- In bootstrap, pass `orders` to `run()` instead of `submit_operation`. Mypy must reject the incompatible argument.
- Call domain `submit()` with a `SubmittedOrder`. Mypy must reject the wrong state.
- In `entrypoints.py`, import `shop.adapters`. Import Linter must reject the dependency between independent siblings.
- In `domain.py`, import `shop.application`. Import Linter must reject the outward dependency.

After removing each violation, rerun the check command and confirm that normal submission still works.
These probes establish the exercised restrictions, not all possible bypasses.

## Apply the example to real storage

For persistent state, replace the demonstration store only after defining eligibility, conflicts, and the supported writer model.
Apply the [persistence guidance](../actions-and-methods/data.md#data-m01) for conditional writes, constraints, transactions, and retries.
The simple `get()` followed by `save()` sequence provides no concurrent-write guarantee.
Types do not establish authorisation, current state, or external outcomes.

## Return to the repository task

Return to the [consumer-facing verification methods](../actions-and-methods/verification.md#verify-m05).
Apply only the mechanism justified by the authorised change.
Keep the repository's existing tools, runner, and required checks unless adoption was requested.
Verify the actual change through its affected callers and supported workflow.
Consulting or running this demonstration does not establish that the repository task is complete.
Report the checks actually run and any remaining verification limits.
