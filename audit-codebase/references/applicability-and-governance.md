# Standards applicability, artifact roles, and reference governance

Detailed applicability and governance rules supporting [select-relevant-standards.md](select-relevant-standards.md).
Load this file when establishing repository-level adoption boundaries, resolving unclear artifact
roles, or maintaining requirements and actions in this library.

## Source provenance

This library moved from `codex/standards` at revision `ac5e966298db548bb5356b3073739060a95ed2f2`.
Current area identifiers preserve their source conditions; [legacy-ids.md](legacy-ids.md) translates
earlier `CS-*`/`DD-*`/`WP-*` identifiers and method headings. Cite the bundle repository revision
for new adoptions; historical revisions retain their original identifiers and paths.

## Detailed applicability and multi-component scope

- **Existing repositories:** Follow established tools, commands, and checks. Safeguards for changed
  behavior stay within the authorized task—a feature task does not trigger repository-wide adoption.
  Framework, checker, package-manager, language, or checking-policy changes require an explicit user
  request; new repository-wide requirements need requested adoption.
- **Multi-component repositories:** Establish which components, shared dependencies, and
  cross-component contracts each requirement governs. Shared Git storage alone does not require one
  toolchain or verification command. Preserve adopted repository-wide and cross-component checks.
- **Missing or incomplete metadata:** Follow the selected source revision rather than substituting
  the installed latest copy. If an adopted revision is unavailable, leave dependent conclusions
  unverified and continue independent work. An explicit instruction to follow a standard remains
  binding even when revision or scope metadata is incomplete.
- **Once adopted:** Requirements apply within their stated conditions, exceptions, and transitions
  without discretionary per-change opt-outs.

## Artifact roles within selected scope

Separate the **conformance subject** (judged against requirements) from **supporting evidence**
(used to verify a claim about that subject). Names, extensions, locations, and executability alone
do not establish role; clarify unknown roles before drawing dependent conclusions.

| Artifact role | Default treatment within selected scope |
|---|---|
| Supported applications, libraries, services, and maintained developer tools | Assess relevant engineering outcomes and supported contracts (a verification tool shipped as a product is itself an implementation subject). |
| Operative runtime, build, dependency, checker, and CI configuration | Assess relevant requirements for the behavior, integration, selection, and enforcement it controls. |
| Tests and verification helpers | Assess their verification function and evidence credibility without applying application-architecture rules to embedded samples. |
| Evaluation targets, fixtures, reference applications, and intentionally invalid examples | Treat as supporting material by default; do not standardize internals or fix deliberate defects merely because they execute. |
| Generated or third-party internals | Exclude from authored-implementation conformance; integration, generation rules, and delivered-artifact contracts remain assessable. |
| Skills, documentation, and agent instructions | Assess applicable instructional/doc rules; quoted examples do not become supported applications. |

Apply the selected boundary to compliance findings, adoption proposals, and optional maintainability
recommendations alike. Role changes or relocation do not override accepted scope exclusions;
promotion to a supported product needs an explicit scope decision.

**Conformance scope vs. execution permission:** A standards-assessment exclusion may still permit
verification execution, whereas a prohibition on executing retired archived implementations applies
through callers, tests, and wrappers. Preserve required check coverage, report what supporting
material cannot substantiate without recommending excluded internal refactors, and leave the
subject's claim unverified only when other permitted evidence does not establish it.

## Reference allocation and example governance

- **Identifiers:** `AREA-R##` (required property), `AREA-A##` (conditional contributor action),
  `AREA-M##` (descriptive implementation/assessment method). Allocate append-only per area and type;
  never renumber existing provisions or reuse retired IDs. Cite provision ID, owning file, and
  selected source revision.
- **Clause structure:** Each requirement states its required outcome and links `Enforcement and
  verification:`, `Related requirements:`, and `Required actions, when triggered:`. Supporting links
  never add obligations, adopt tools, or trigger execution merely because a requirement is assessed.
- **Package requirements:** Titles name a technology-independent capability; clause text prescribes
  the package. Capability labels do not authorize silent substitution when a package requirement is
  adopted.
- **Examples:** Keep short illustrations and recipes beside the method they explain; place
  standalone worked scenarios under `examples/`. State governing requirements, illustrative choices,
  and limits clearly—illustrative syntax never makes required settings optional.
- **New-repository defaults & personal stack profiles:** New-repository setup and technology groups
  (`SETUP`, `PY`, `JS`, `REACT`) capture opinionated baseline choices (e.g. `uv`, `Ruff`, `mypy`,
  `FastAPI`, `Vite`, `Playwright`, `Scrapling`). Creating a repository or spike does not adopt them.
  When adopted, production requirements apply to production code and upon spike promotion; a bounded
  spike does not require full production CI solely to answer its question.
