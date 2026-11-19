# Agent instructions requirements

Select applicable groups through the [standards selector](../select-relevant-standards.md). Apply its [applicability and reference types](../select-relevant-standards.md#applicability). Section conditions remain part of each requirement when cited alone.

## Agent instructions

Apply these properties within the adopted or explicitly instructed scope, retaining each clause's own conditions. These are not limited to new repositories.

<a id="cs-067"></a>
<a id="agent-r01"></a>
### AGENT-R01. Usable agent instructions

Skills and other agent instructions make their applicability, required inputs, permitted actions, material decisions, expected outputs, and completion conditions clear. They use precise language and consistent terminology.

Dependencies and prerequisites appear before the actions that need them, either directly or through clear references. Instructions distinguish required, conditional, and optional work. They contain no unresolved contradictions that affect supported execution. Explicit precedence and conditions may resolve apparent conflicts.

Where work passes to another skill, workflow, person, or agent, instructions identify the recipient, the information to pass, and the recipient's next responsibility.

An agent can follow the instructions and their required references without relying on unavailable conversation history.

Enforcement and verification: [Agent instruction design, AGENT-M01](../actions-and-methods/agent-instructions.md#agent-m01), [Instruction verification, AGENT-M02](../actions-and-methods/agent-instructions.md#agent-m02).

Required actions, when triggered: [Maintain affected instructions, AGENT-A01](../actions-and-methods/agent-instructions.md#agent-a01).

Concise guidance with links can satisfy these properties. These properties do not prescribe headings, document length, a template, or a README in every directory.
