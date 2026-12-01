# Standards governance and policy authoring

Authoritative applicability, artifact-role, and policy-authoring rules for the `audit-codebase` standards library.

## 1. Applicability and scope rules

- **Opt-in only:** Installing, reading, or assessing this library **never** adopts it. A repository's `AGENTS.md` (or explicit task instruction) defines which [adoption profile](profiles.md) or individual requirements, source revision, component scope, exceptions, and transitions apply.
- **Named profiles:** Repositories may adopt a named profile from [profiles.md](profiles.md) (`Lightweight` or `Production`, extensible with future profiles) or select individual IDs. Within any named profile, membership is strictly **IN** or **OUT** (no optional requirements); uncommitted State 0 spikes live outside standards (for example, in gitignored `.scratch/`).
- **Preserve existing repos:** Keep established frameworks, checkers, package managers, languages, and required checks unless the user explicitly requests adoption or migration. New-repo defaults (`SETUP`, `PY`, `REACT`) apply only when explicitly adopted or instructed.
- **Pinned source revisions:** Follow the recorded source revision rather than substituting installed latest. If a pinned revision is unavailable, leave dependent conclusions unverified and continue independent work. Incomplete metadata does not cancel an explicit instruction to follow a standard.
- **Multi-component repos:** Map each requirement to the components and cross-component contracts it governs; shared Git storage alone does not require one toolchain or single command.
- **Reference types:**
  - `AREA-R##`: required property on the supported system (enclosing conditions stay binding when cited alone; package requirements prescribe the named tool when adopted).
  - `AREA-A##`: conditional contributor action (applies only when its trigger occurs; adds no new gates, tool migrations, or extra review rounds).
  - Allocate identifiers append-only per area and type; never renumber or reuse retired IDs.

## 2. Artifact roles within selected scope

Separate **conformance subjects** from **supporting evidence**. Apply scope exclusions consistently to compliance, adoption, and optional maintainability findings; relocating excluded code does not revoke its exclusion (promotion to a product needs an explicit decision).

| Artifact role | Default treatment |
|---|---|
| Applications, libraries, services, maintained developer tools | Conformance subject (a shipped verification tool is itself a subject). |
| Runtime, build, dependency, checker, and CI config | Conformance subject for the behaviour, selection, and enforcement it controls. |
| Tests and verification helpers | Assess verification credibility; do not apply application-architecture rules to embedded samples. |
| Evaluation fixtures, reference apps, intentionally invalid examples | Supporting material—never standardize internals or fix deliberate defects. |
| Generated or third-party internals | Exclude internals; generation rules and delivered contracts remain assessable. |
| Skills, docs, and agent instructions | Assess instructional/doc rules; quoted examples are not supported applications. |

**Exclusion vs. execution:** An assessment exclusion may still permit running required checks, whereas prohibited retired/archived code must **never** be executed (including via callers/wrappers)—block the affected gate, report it unverified, and continue independent permitted checks.

## 3. Authoring or updating repository standards policy

Run this procedure **only** when the user expressly requests creating or updating repository-local standards policy. Limit edits to local policy (`AGENTS.md` or referenced policy) and directly related docs—never edit global standards here.

1. **Reuse adequate evidence:** Do not re-run a broad audit when adequate recent assessment evidence already covers the scope; refresh only material gaps.
2. **Confirm proposed adoption before writing** (`#confirm-proposed-adoption`):

<a id="confirm-proposed-adoption"></a>
### Confirm proposed adoption
Before writing any new or revised adoption into `AGENTS.md` or referenced policy, summarise the proposed adoption profile or requirement IDs, pinned source revision, component/activity scope, exceptions, transitions, and unresolved gaps, and ask the user whether to accept all, accept a subset, or revise. Wait for an explicit reply. Delegating selection, requesting a policy update, or authorising autonomous implementation does **not** confirm an unconfirmed adoption proposal. (Recording an already-confirmed selection or a standalone artifact-role exclusion needs no repeated gate.)

3. **Record and verify:**
   - Resolve symlinks to locate the maintained source and verify files match the pinned revision (a moving symlink is a location, not a revision pin).
   - Reference an [adoption profile](profiles.md) (`Lightweight` or `Production`) or shared requirement IDs (`AREA-R##`), owning file path, and retrievable source revision rather than copying global prose. Original local rules are fine without invented shared IDs.
   - Record component applicability, exceptions/transitions with end conditions, and existing check commands—explicitly distinguishing *required* controls from *implemented and verified* controls.
   - Never weaken policy silently to manufacture compliance.
