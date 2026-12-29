# Dynamic Version Migration Engine

## Objective

This skill is not a collection of fixed migration pairs. It is a reusable engine that accepts a detected source version and a user-selected target version, then constructs an evidence-backed migration plan for that pair.

The engine should remain usable as Spring Boot releases new feature lines. New releases require updated evidence, not a rewritten workflow.

## Inputs

Required:
- Detected effective Spring Boot source version.
- User-selected target Spring Boot version, or the documented default when omitted.

Discover from the repository:
- Maven or Gradle and exact wrapper/runtime versions.
- Java runtime, compiler target and toolchain.
- Single-module or multi-module structure.
- Spring Framework and Spring portfolio dependencies.
- Third-party integrations, plugins, containers and deployment environment.
- Database, messaging, serialization and public API compatibility constraints.

Ask the user only when the target or a material migration policy is ambiguous. Do not ask for information that can be discovered from the repository.

## Version-aware planning

For source S and target T:

1. Resolve S from the effective build, not merely the first version string found.
2. Resolve T exactly. If the user says “latest”, consult the official release listing if network access is available.
3. Determine whether S → T is an upgrade or downgrade.
4. Enumerate every GA feature/minor line crossed between S and T.
5. Retrieve or read the official migration guide, release notes and patch notes relevant to each crossed line.
6. Build a transition graph. Each edge is a documented release boundary; annotate it with:
   - source and target release lines;
   - mandatory/recommended/review-only status;
   - breaking changes and removals;
   - deprecations and replacements;
   - Java/framework/build requirements;
   - dependency and plugin compatibility;
   - configuration and behavior changes;
   - official evidence URLs and checked date.
7. Select safe checkpoints. Prefer documented bridge releases and a compatible current-line patch before a feature boundary where practical.
8. Mark unknown edges as blocked. Do not route around missing evidence unless official guidance establishes a safe alternative.
9. Produce a complete staged migration plan before edits.

Patch versions should be treated individually when patch notes affect security, dependencies, behavior or compatibility. It is not normally necessary to execute every patch release as a separate source-code migration stage.

## Any-version support and its boundary

“Any version” means the workflow can analyze any source/target pair and adapt its route as new releases appear. It does not mean every version pair is guaranteed to be migratable, or that an offline model knows releases that postdate its bundled references.

The skill may migrate a version not listed in the local catalog only when it can obtain reliable version-specific evidence from official sources. If it cannot, it must stop before making unsupported changes and state:
- exact source and target versions;
- missing release line or document;
- compatibility facts that remain unknown;
- what official documentation needs to be added to the local knowledge base.

## Evidence hierarchy

Use sources in this order:

1. Official Spring Boot migration guide for the target boundary.
2. Official Spring Boot release notes for every crossed feature line.
3. Official Spring Boot system requirements for the exact target patch.
4. Official Spring Framework and Spring portfolio release notes/compatibility matrices.
5. Official third-party library and build-plugin compatibility documentation.
6. The repository's own tests, build files and runtime configuration.

Do not use model memory as evidence for exact version requirements or API replacements. Third-party articles may help locate official sources but do not override them.

## Transition execution contract

For every selected transition stage:

1. Record baseline build/test status.
2. Upgrade Maven parent/BOM/plugin first, or Gradle root plugins/conventions/version catalog first.
3. Validate the root build and resolved dependency graph.
4. Migrate child modules one at a time in dependency-aware order.
5. Review every diff against the exact stage evidence.
6. Compile, test, package and run relevant smoke/contract tests.
7. Complete the stage gate record.
8. Only after all repository modules are stable, proceed to the next stage.

Never jump to the final target in the parent POM and then leave modules half-migrated across multiple Boot generations unless the build's design explicitly supports that arrangement.

## Output contract

Before editing, show:
- detected source version and requested target version;
- whether this is an upgrade or downgrade;
- proposed stage path and why each stage is included;
- evidence source for every transition;
- Java/build/dependency compatibility risks;
- missing evidence or blocked assumptions;
- baseline commands to run.

During execution, maintain a stage-by-stage record. At completion, report actual changed files and observed test results. Distinguish passed, failed, skipped and not-run checks.

## Knowledge-base maintenance

When a new Spring Boot feature line is released:
- Add its official release notes and migration guide to source-register.md.
- Add a transition note using transition-template.md when there are migration-sensitive changes.
- Update version-catalog.md with exact GA version, date, system requirements and evidence.
- Update compatibility-matrix.md only with verified facts and source links.
- Add regression scenarios for new breaking changes.
- Keep old transition references; do not replace historical evidence with current summaries.
