# Official property-appendix version and source audit

**Retrieved:** 2026-12-30  
**Purpose:** establish exact-version source provenance and a reproducible way to generate the official property appendix for each selected patch, without trusting a mismatched docs-site response.

## Exact release-tag source locations

| Route endpoint | Exact source tag | Appendix source |
|---|---|---|
| 3.5.16 | `v3.5.16` | [application-properties/index.adoc](https://github.com/spring-projects/spring-boot/blob/v3.5.16/spring-boot-project/spring-boot-docs/src/docs/antora/modules/appendix/pages/application-properties/index.adoc) |
| 4.0.11 | `v4.0.11` | [application-properties/index.adoc](https://github.com/spring-projects/spring-boot/blob/v4.0.11/documentation/spring-boot-docs/src/docs/antora/modules/appendix/pages/application-properties/index.adoc) |
| 4.1.4 | `v4.1.4` | [application-properties/index.adoc](https://github.com/spring-projects/spring-boot/blob/v4.1.4/documentation/spring-boot-docs/src/docs/antora/modules/appendix/pages/application-properties/index.adoc) |
| 4.2.1 | `v4.2.1` | [application-properties/index.adoc](https://github.com/spring-projects/spring-boot/blob/v4.2.1/documentation/spring-boot-docs/src/docs/antora/modules/appendix/pages/application-properties/index.adoc) |

The exact-tag entry points include Antora references to generated `partial$configuration-properties/*.adoc` files. Those partials are not committed beside the entry point.

## Important correction: the exact appendix is reproducible from each source tag

The earlier audit correctly identified that the checked-in Antora entry point does not contain the generated property rows, but it stopped short of documenting the exact source-build route. The official source tags define a Gradle task named `documentConfigurationProperties` in the Spring Boot documentation module. The task aggregates configuration metadata and writes generated AsciiDoc property partials.

Verified task implementation:
- [Boot 3.5.16 documentation build](https://github.com/spring-projects/spring-boot/blob/v3.5.16/spring-boot-project/spring-boot-docs/build.gradle)
- [Boot 4.0.11 documentation build](https://github.com/spring-projects/spring-boot/blob/v4.0.11/documentation/spring-boot-docs/build.gradle)
- [Boot 4.1.4 documentation build](https://github.com/spring-projects/spring-boot/blob/v4.1.4/documentation/spring-boot-docs/build.gradle)
- [Boot 4.2.1 documentation build](https://github.com/spring-projects/spring-boot/blob/v4.2.1/documentation/spring-boot-docs/build.gradle)
- [Boot 4.2.1 DocumentConfigurationProperties task](https://github.com/spring-projects/spring-boot/blob/v4.2.1/buildSrc/src/main/java/org/springframework/boot/build/context/properties/DocumentConfigurationProperties.java)
- [Boot 4.2.1 Snippets implementation](https://github.com/spring-projects/spring-boot/blob/v4.2.1/buildSrc/src/main/java/org/springframework/boot/build/context/properties/Snippets.java)

The task's output directory is `documentation/spring-boot-docs/build/generated/docs/application-properties/` for 4.x and `spring-boot-project/spring-boot-docs/build/generated/docs/application-properties/` for 3.5.x.

### Exact-tag generation commands

Use a separate clean checkout/worktree for each tag. Run the command from that checkout root, using that tag's own Gradle wrapper and a compatible JDK. Do not run a task from one tag and label its output as another tag.

| Exact tag | Gradle task |
|---|---|
| `v3.5.16` | `./gradlew --no-configuration-cache --rerun-tasks :spring-boot-project:spring-boot-docs:documentConfigurationProperties` |
| `v4.0.11` | `./gradlew --no-configuration-cache --rerun-tasks :documentation:spring-boot-docs:documentConfigurationProperties` |
| `v4.1.4` | `./gradlew --no-configuration-cache --rerun-tasks :documentation:spring-boot-docs:documentConfigurationProperties` |
| `v4.2.1` | `./gradlew --no-configuration-cache --rerun-tasks :documentation:spring-boot-docs:documentConfigurationProperties` |

Expected output directories:
- 3.5.16: `spring-boot-project/spring-boot-docs/build/generated/docs/application-properties/`
- 4.0.11, 4.1.4, 4.2.1: `documentation/spring-boot-docs/build/generated/docs/application-properties/`

A successful task exit is required. Preserve the complete Gradle log and output directory. Record the Git tag and resolved commit SHA, JDK version, Gradle wrapper version, task command, task exit code, generated file count, and SHA-256 for every generated partial. If the task fails, retain the failure log and leave the affected review units NOT-COVERED; do not substitute the online docs page.

### Route-by-route evidence package

Generate each of the four versions once, then compare only these exact pairs:

| Route | Source output | Target output | Required review units |
|---|---|---|---|
| 3.5.16 → 4.0.11 | generated output from `v3.5.16` | generated output from `v4.0.11` | added keys, removed keys, changed displayed defaults |
| 4.0.11 → 4.1.4 | generated output from `v4.0.11` | generated output from `v4.1.4` | added keys, removed keys, changed displayed defaults |
| 4.1.4 → 4.2.1 | generated output from `v4.1.4` | generated output from `v4.2.1` | added keys, removed keys, changed displayed defaults |

Store the outputs and comparison reports in a route-specific evidence directory. Do not overwrite a version's generated output with another build. Keep the three review dimensions separate in each report. Manually inspect duplicate/grouped rows, values containing AsciiDoc delimiters, and any key whose displayed form differs from its metadata name. A blank displayed default is not the same as a default value of an empty string unless the source metadata proves that distinction.

## Documentation-site endpoint check

The versioned documentation URLs were checked:

| Requested endpoint | HTTP result | Version in returned page metadata | Exact requested patch served? |
|---|---:|---|---|
| [Boot 3.5.16 appendix](https://docs.spring.io/spring-boot/3.5.16/appendix/application-properties/index.html) | 200 | 3.5.16 | Yes |
| [Boot 4.0.11 appendix](https://docs.spring.io/spring-boot/4.0.11/appendix/application-properties/index.html) | 200 | 4.0.10 | No |
| [Boot 4.1.4 appendix](https://docs.spring.io/spring-boot/4.1.4/appendix/application-properties/index.html) | 200 | 4.1.3 | No |
| [Boot 4.2.1 appendix](https://docs.spring.io/spring-boot/4.2.1/appendix/application-properties/index.html) | 200 | 4.2.0 | No |

A successful HTTP response and requested URL path are not proof of exact patch content. The returned page metadata identifies the preceding patch for the last three URLs. Use the exact-tag build procedure above instead.

## Existing appendix diffs and evidence boundary

The local appendix comparisons remain discovery baselines only:

- 3.5.16 → 4.0.10: `property-appendix-diff-3-5-16-to-4-0-10.md`
- 4.0.10 → 4.1.3: `property-appendix-diff-4-0-10-to-4-1-3.md`
- 4.1.3 → 4.2.0: `property-appendix-diff-4-1-3-to-4-2-0.md`

They must not be relabelled as exact selected-route patch comparisons.

## Nine exact-route review units — current status

| Route | Added keys | Removed keys | Changed displayed defaults |
|---|---|---|---|
| 3.5.16 → 4.0.11 | NOT-COVERED | NOT-COVERED | NOT-COVERED |
| 4.0.11 → 4.1.4 | NOT-COVERED | NOT-COVERED | NOT-COVERED |
| 4.1.4 → 4.2.1 | NOT-COVERED | NOT-COVERED | NOT-COVERED |

**Current evidence status:** exact source tags, documentation task names, task implementation and output locations have been verified. The four exact-tag documentation tasks have **not** been executed in this environment, so no exact-route generated appendix diff exists yet. The nine units remain NOT-COVERED. This is an evidence gap, not a claim that no changes occurred.

## Scope and limitations

1. The published appendix is not exhaustive of every property available to an application. Additional JARs, third-party libraries and application code can contribute properties.
2. The generated appendix represents Spring Boot's curated documentation snippets. The application classpath metadata comparison remains a separate obligation.
3. Metadata does not expose every dynamic `Environment`/`@Value` lookup, custom binder, runtime condition or semantic behavior change.
4. Do not infer patch-level results from adjacent patch appendices, a BOM, release notes or synthetic-JAR tests.
5. Exact route coverage may be marked complete only after all four exact-tag outputs are generated, provenance and hashes are recorded, all three comparisons are reviewed per route, and the reports are checked for parser/formatting edge cases.
6. Keep application-specific metadata, dynamic lookups, third-party contributions and runtime bindings as separate inventory obligations.

**Next action:** run the four exact-tag Gradle tasks, preserve their outputs/logs/hashes, generate three route reports, and then update the nine unit statuses only from those reports.


## Exact source commit identities and task-path verification

The release tags were dereferenced through the official GitHub Git database. These are the exact commit objects used by the tag names:

| Release tag | Exact commit SHA |
|---|---|
| `v3.5.16` | `0566f6933049aca6bc5ffc6d559fffade9cd2e0c` |
| `v4.0.11` | `f82d519597fecc5fe1338865a5c0643061fdfcca` |
| `v4.1.4` | `bbb0892ca8fe15747afd57ed9f2d7355fb475f55` |
| `v4.2.1` | `7d86639408f0a37eeb3fddb484b2dc393626a5c9` |

The task paths above were checked against each tag's own `settings.gradle`:
- 3.5.16 includes `spring-boot-project:spring-boot-docs`, so its task path is `:spring-boot-project:spring-boot-docs:documentConfigurationProperties`.
- 4.0.11, 4.1.4 and 4.2.1 include `documentation:spring-boot-docs`, so their task path is `:documentation:spring-boot-docs:documentConfigurationProperties`.

The task output directory is relative to the documentation subproject's project directory. Therefore the root-relative output paths in the command table are correct:
- 3.5.16: `spring-boot-project/spring-boot-docs/build/generated/docs/application-properties/`
- 4.x: `documentation/spring-boot-docs/build/generated/docs/application-properties/`

### Release-workflow artifact check

The official GitHub Actions runs associated with these exact tag commits were inspected:
- 3.5.16: Release run `28155991278`
- 4.0.11: Publicize Release run `50119001337`
- 4.1.4: Publicize Release run `50119006557`
- 4.2.1: Publicize Release run `50119013567`

Those runs expose no downloadable workflow artifacts containing generated property appendix partials. The GitHub releases for the four tags also expose no release assets. Therefore there is no existing official CI artifact available through those release runs to substitute for executing the exact-tag documentation tasks.

This verification strengthens provenance and removes ambiguity from the build commands. It does **not** supply the generated appendix rows or close the nine comparison units.

## Critical scope correction from exact-tag task implementation and appendix entry points

The generated active appendix is not a raw dump of every configuration metadata record. The exact-tag task implementation and its registration show two important filters that the comparison must respect:

1. The task consumes the documentation module's `configurationPropertiesMetadataAggregate.files` input, not an arbitrary single Spring Boot JAR. That aggregate is assembled from the documentation build's declared metadata-producing dependencies. A single `spring-boot` or `spring-boot-autoconfigure` JAR is therefore not a valid substitute for the official appendix input.
2. `documentConfigurationProperties` sets `deprecated = false`. The corresponding `documentDeprecatedConfigurationProperties` task writes a separate deprecated-properties output. Do not silently mix deprecated rows into the nine active-appendix review units. If deprecated-property migration is needed, track it as a separate review scope.

The source entry points also differ in their included sections. The 4.2.1 active appendix includes `grpc.adoc`; the 3.5.16 entry point does not. This is a concrete structural difference in the appendix, but it does not by itself establish which property keys were added or removed. The generated partial contents must still be compared.

### Required evidence capture for each exact tag

For each clean tag checkout, capture both the task's resolved input metadata file list and the generated active output. The input list is essential provenance: it proves which project/dependency metadata actually fed the official appendix generator. Record the resolved artifact coordinates or project paths, not only JAR filenames. Preserve the Gradle task output and failure details.

The task registration in the 4.2.1 documentation build wires `configurationPropertyMetadata` to `configurationPropertiesMetadataAggregate.files`, sets `deprecated = false`, and writes to `generated/docs/application-properties`. The task implementation filters metadata by the configured prefixes and deprecation state before writing AsciiDoc snippets. Consequently:

- Compare only the partial files included by that tag's `application-properties/index.adoc` when calculating active appendix added and removed keys.
- Parse property keys and displayed defaults from generated AsciiDoc rows; do not treat every metadata property as a documented appendix row.
- Keep the exact per-tag appendix include list alongside the generated output. A category appearing in one version and not another must be reported as a section-level difference, not guessed into a property-key count.
- Treat the separate deprecated-properties output as out of scope for these nine active-appendix units unless the review scope is explicitly expanded.
- Keep the existing classpath metadata comparison script as a separate application-classpath check. It is not a replacement for the official appendix comparison.

### Parser and comparison acceptance checks

Before any of the nine units can move to COVERED, the comparison must demonstrate all of the following against actual generated outputs:

1. Every active partial referenced by the tag's appendix entry point is present and included in the comparison.
2. Every generated property row is parsed exactly once, including grouped/compound rows.
3. Property names are normalized without changing their literal key spelling.
4. Displayed defaults distinguish “not displayed/no default” from an explicitly displayed empty string.
5. AsciiDoc escaping, table delimiters, line wrapping and values containing punctuation do not truncate or merge rows.
6. The added-key and removed-key sets are computed from parsed active appendix rows, while displayed-default changes are computed only for keys present in both versions.
7. A second independent count of parsed rows agrees with the report totals; all unmatched or unparsed rows are listed for manual review.

A task command, task source inspection, metadata aggregate declaration, or synthetic parser test is not generated release evidence. Until all four exact-tag builds and all three pairwise reports pass these checks, the nine review units remain NOT-COVERED.


## Execution order update: one major jump at a time

The review is now being executed sequentially rather than attempting all three routes in one pass.

### Active route: 3.5.16 → 4.0.11

Only this route is in scope for the current pass. Its three review dimensions are:

| Review dimension | Status | Reason |
|---|---|---|
| Added active appendix property keys | NOT-COVERED | Exact-tag generated output comparison is not yet available |
| Removed active appendix property keys | NOT-COVERED | Exact-tag generated output comparison is not yet available |
| Changed displayed defaults for common keys | NOT-COVERED | Exact-tag generated output comparison is not yet available |

A separate source-level comparison is recorded in [property-appendix-source-generator-diff-3-5-16-to-4-0-11.md](property-appendix-source-generator-diff-3-5-16-to-4-0-11.md). It identifies generator-prefix differences in the exact release-tag source, but explicitly does not treat those differences as concrete property additions/removals/default changes.

### Deferred routes

The 4.0.11 → 4.1.4 and 4.1.4 → 4.2.1 comparisons are deferred until the first route has actual generated-output evidence and its parser/comparison process has been validated. Do not spend this pass on the later routes.

### Environment limitation encountered

A local attempt to clone the exact Spring Boot 3.5.16 source tag failed because this environment could not resolve `github.com`. Consequently, the exact Gradle documentation tasks could not be run here and no generated property partials were produced. This is an execution limitation, not evidence that the Gradle tasks themselves fail.

**Current conclusion:** the first route has verified source-level generator findings, but its three property-diff review units remain NOT-COVERED. Do not mark this route complete until both exact-tag generated outputs have been captured and compared.

## Maven-first migration validation versus upstream appendix generation

The migration skill's primary application workflow is **Maven-first**. Do not require a Maven application to adopt Gradle, and do not change an application's build system merely to perform a migration property check.

For each exact source and target application build, resolve its real runtime classpath with the Maven Wrapper and compare every packaged configuration-metadata resource:

```bash
./mvnw -q -DincludeScope=runtime dependency:build-classpath \
  -Dmdep.outputFile=target/runtime-classpath.txt
```

Run this independently in the source and target worktrees and preserve the effective POM, dependency tree, resolved classpath, wrapper/JDK versions, and per-module evidence. Use `scripts/compare-configuration-metadata.py` to compare the resulting classpaths. Repeat for each deployable module and relevant test classpath. This is the primary Maven-based check for properties contributed by the actual application dependency graph.

**Important boundary:** this Maven classpath comparison is not a substitute for the official Spring Boot documentation appendix comparison. The official generated appendix is produced by Spring Boot's own Gradle documentation build from its documentation module's aggregated metadata inputs. The user's application does not need Gradle for migration; Gradle is relevant here only as an upstream evidence-generation mechanism if exact generated appendix rows are required.

For the active 3.5.16 → 4.0.11 route, keep the evidence dimensions separate:

1. **Maven application-classpath metadata:** primary migration evidence; can be completed from the actual source/target application Maven builds when those POMs and resolved classpaths are available.
2. **Official active-appendix additions/removals/default changes:** supplementary framework-wide documentation evidence; only claim exact results from exact-tag generated appendix output or another verified exact-patch artifact.
3. **Application-owned/dynamic configuration:** inspect source lookups, custom binders, profiles and deployment configuration separately; Maven metadata alone cannot prove these are complete.

Do not mark the three official appendix review units COVERED merely because the Maven classpath comparison passes. Conversely, do not block ordinary Maven application migration on running Gradle: report the appendix evidence gap separately and continue only with migration decisions supported by the available exact-version Maven/application evidence. Never invent missing appendix results or treat a neighbouring patch's appendix as the exact target.

For this PR's current task, stay on 3.5.16 → 4.0.11. The later routes remain deferred.
