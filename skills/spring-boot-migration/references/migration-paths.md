# Migration Path Selection

## Core rule

The migration engine is source-version and target-version agnostic. It must support any valid Spring Boot GA version pair for which the required official evidence and project compatibility information can be established. The examples in this file are illustrative, not an allow-list.

Never infer a migration path from a memorized table alone. Parse the exact source and target versions, discover the intervening release lines, and use official Spring guidance to decide which are mandatory stages, recommended stabilization points, or review-only checkpoints.

## Supported request shapes

The same engine handles all of these patterns:

- Patch update: 3.5.0 → 3.5.9
- Minor/feature update: 4.0.x → 4.1.x
- Major update: 3.5.x → 4.0.x
- Multi-line update: 3.5.x → 4.2.x
- Older-to-current update: 2.x → 4.x, with documented bridge stages
- Future release update: current known line → a later GA line, after official evidence is acquired
- Downgrade: target is older than source, only after impact analysis and explicit user approval

Do not promise that every source/target pair is technically compatible. The skill supports planning and executing the analysis for any pair; the actual migration may be blocked by Java requirements, removed APIs, dependencies, runtime constraints, unsupported bridges or data compatibility.

## Dynamic route-generation algorithm

1. **Discover source version.** Read the effective Maven POM, parent/BOM properties, Gradle plugins/version catalogs and dependency constraints. Resolve conflicts and identify the effective Spring Boot version. Never rely on one text search if multiple declarations exist.
2. **Resolve target version.** Use the user's exact target. If omitted, apply the skill's default (4.2.0). If “latest” is requested, resolve it from the official release listing when online; offline, use only the dated catalog snapshot and state its age.
3. **Normalize versions.** Separate major, minor, patch and qualifier. Production migrations default to GA releases. Do not silently turn a milestone/RC/snapshot into a GA release.
4. **Discover release lines.** Obtain the official release history and upgrading/migration documentation for every feature line between source and target. For older sources, include every relevant historical release note and documented bridge.
5. **Classify transitions.** For each boundary, classify it as:
   - mandatory intermediate stage (official guidance or technical compatibility requires it);
   - recommended stabilization stage (reduces risk, such as a documented bridge release);
   - review-only release line (must read notes, but code can move directly if official guidance permits).
6. **Choose patch checkpoints.** Use a verified compatible patch at the current line before crossing a feature boundary where practical. Do not upgrade every patch one by one unless patch notes, security requirements or project constraints justify it.
7. **Check platform requirements at each stage.** Verify JDK, Spring Framework, Maven/Gradle, servlet/Jakarta, Kotlin/Groovy, native image, plugins and all third-party integrations against official compatibility data.
8. **Create a staged plan.** Each stage must specify from/to versions, reason for the stage, source evidence, expected changes, validation commands, rollback point and exit criteria.
9. **Execute one stage at a time.** Complete the full repository workflow and stabilize the entire application at each selected stage before advancing.
10. **Recompute when blocked.** If a stage is unavailable or incompatible, do not skip it by guesswork. Re-evaluate official supported routes and present safe alternatives.

## Historical bridge examples

These are known examples from the bundled evidence and must be rechecked against the exact versions:

- Before crossing from Boot 2.x to 3.0, the official 3.0 migration guide recommends the latest suitable 2.7.x line.
- Before crossing from earlier Boot 3.x lines to 4.0, official 4.0 release guidance recommends first reaching 3.5.
- From 3.5 to 4.2, review the 4.0 major migration boundary, then 4.1 and 4.2 release notes. Each line is a possible stabilization stage, but the exact patch and execution route must be selected from current official guidance.
- From 4.0 to 4.1 or 4.1 to 4.2, read all relevant intervening release and patch notes and resolve deprecations/removals.

Do not extrapolate these examples to future releases or unrelated version pairs without checking official documentation.

## Version transition is not module order

The version path determines the Boot version stage. The repository workflow determines the component order within each stage:

- Maven parent/aggregator POM first.
- Then one child module at a time in dependency-aware order.
- Each component passes its own Analyze → Change → Review → Validate → Stabilize → Record gate.
- Once the full repository is stable at one selected Boot stage, begin the next stage.
- For Gradle, treat root plugins, convention plugins and version catalogs as the parent-level gate.

For a multi-module repository, prefer completing and validating each selected version stage across the repository before advancing to the next stage. Do not leave the root build and child modules on incompatible Boot generations unless the build explicitly supports that temporary state.

## Online and offline evidence policy

- **Online:** retrieve the official Spring Boot upgrading page, source/target system requirements, release notes, migration guide and official project compatibility matrices. Include URLs and access date in the plan. Verify exact patch notes.
- **Offline:** use only bundled references. If any required release line, patch, migration guide or compatibility fact is missing, stop before making the affected changes and report the exact gap.
- Never fabricate a release number, compatibility claim, replacement API, property migration or build plugin requirement.
- Third-party blogs can help locate an issue but cannot replace official evidence for a migration decision.

## Downgrade handling

A downgrade is a separate risk-managed operation, not a normal forward migration in reverse. Before editing:

- Identify APIs, configuration keys, dependencies and bytecode unavailable in the target.
- Assess database schema, persisted serialized data, cache formats, messages and external contracts.
- Check whether application data written by the newer version can be read by the older version.
- Check deployment rollback and mixed-version operation.
- Present the risks and obtain explicit approval before changing files.


## Mandatory documentation coverage gate

Before approving a generated route, read documentation-coverage.md and check every feature line and transition in the route. Build a route coverage table:

| Release/transition | Release notes | Upgrade/migration guide | Requirements | Dependency/BOM | Properties/API changes | Patch notes | Status |
|---|---|---|---|---|---|---|---|

Each cell must be VERIFIED, PARTIAL, NOT-COVERED or NOT-APPLICABLE with a reason. A route is not ready for code edits if a material category remains NOT-COVERED.

## Evidence-aware route behavior

- A release line can be a review-only checkpoint for code execution, but it is never a review-only documentation checkpoint: its migration-relevant release notes still need to be reviewed.
- Do not assume a direct version jump eliminates the need to understand intervening releases.
- If a target's local references are less complete than the source line, use the weakest coverage status for the route.
- When the requested project does not use a technology mentioned in a release note, record the technology as not applicable only after checking the project's dependency/build/source inventory.
- The route report must list the actual local reference files read and all uncovered topics.