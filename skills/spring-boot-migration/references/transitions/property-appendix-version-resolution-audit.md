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
