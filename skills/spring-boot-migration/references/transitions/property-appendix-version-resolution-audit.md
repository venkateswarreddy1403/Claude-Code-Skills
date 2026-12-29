# Official property-appendix version and source audit

**Retrieved:** 2026-12-30  
**Purpose:** establish exact-version source provenance and determine whether the generated application-properties appendix can be compared for the selected migration route.

## Exact release-tag source locations

The official Spring Boot repository contains the following exact release tags and source appendix entry points:

| Route endpoint | Exact source tag | Appendix source |
|---|---|---|
| 3.5.16 | `v3.5.16` | [application-properties/index.adoc](https://github.com/spring-projects/spring-boot/blob/v3.5.16/spring-boot-project/spring-boot-docs/src/docs/antora/modules/appendix/pages/application-properties/index.adoc) |
| 4.0.11 | `v4.0.11` | [application-properties/index.adoc](https://github.com/spring-projects/spring-boot/blob/v4.0.11/documentation/spring-boot-docs/src/docs/antora/modules/appendix/pages/application-properties/index.adoc) |
| 4.1.4 | `v4.1.4` | [application-properties/index.adoc](https://github.com/spring-projects/spring-boot/blob/v4.1.4/documentation/spring-boot-docs/src/docs/antora/modules/appendix/pages/application-properties/index.adoc) |
| 4.2.1 | `v4.2.1` | [application-properties/index.adoc](https://github.com/spring-projects/spring-boot/blob/v4.2.1/documentation/spring-boot-docs/src/docs/antora/modules/appendix/pages/application-properties/index.adoc) |

The exact-tag source files were retrieved successfully. The source entry points include Antora references to `partial$configuration-properties/*.adoc`; those generated partials are not present as ordinary files at the linked source paths.

## Why exact source tags do not yet close the nine review units

Spring Boot documents that its Antora site includes generated content that is not committed to Git. In particular, the application-properties appendix is generated from aggregated configuration metadata during the documentation build and included through the Antora zip-contents collector. The documentation build's `documentConfigurationProperties` task consumes aggregated `META-INF/spring-configuration-metadata.json` resources and writes generated appendix partials.

Official implementation/build evidence:

- [Spring Boot Antora documentation process](https://github.com/spring-projects/spring-boot/wiki/Antora) — explains that generated configuration-property appendix content is packaged into an aggregate-content ZIP.
- [Boot 4.2.1 documentation module build](https://github.com/spring-projects/spring-boot/blob/v4.2.1/documentation/spring-boot-docs/build.gradle) — defines the configuration metadata aggregate and generated documentation tasks.
- [Boot 3.5.16 documentation module build](https://github.com/spring-projects/spring-boot/blob/v3.5.16/spring-boot-project/spring-boot-docs/build.gradle) — shows the corresponding version-specific documentation build.
- [Antora zip contents collector](https://github.com/spring-io/antora-zip-contents-collector-extension) — describes how generated content ZIPs are incorporated into Antora.

Therefore, an exact Git tag proves the source version, but the checked-in appendix entry point alone does not contain the property rows/defaults needed for a reliable diff. The generated aggregate-content ZIP or a successful exact-tag documentation build is still required.

## Documentation-site endpoint check

The versioned documentation URLs were also checked:

| Requested endpoint | HTTP result | Version in returned page metadata | Exact requested patch served? |
|---|---:|---|---|
| [Boot 3.5.16 appendix](https://docs.spring.io/spring-boot/3.5.16/appendix/application-properties/index.html) | 200 | 3.5.16 | Yes |
| [Boot 4.0.11 appendix](https://docs.spring.io/spring-boot/4.0.11/appendix/application-properties/index.html) | 200 | 4.0.10 | No |
| [Boot 4.1.4 appendix](https://docs.spring.io/spring-boot/4.1.4/appendix/application-properties/index.html) | 200 | 4.1.3 | No |
| [Boot 4.2.1 appendix](https://docs.spring.io/spring-boot/4.2.1/appendix/application-properties/index.html) | 200 | 4.2.0 | No |

A successful HTTP response and requested URL path are not proof of exact patch content. The returned page metadata identifies the preceding patch for the last three URLs.

## Existing appendix diffs and evidence boundary

The local appendix comparisons remain discovery baselines only:

- 3.5.16 → 4.0.10: `property-appendix-diff-3-5-16-to-4-0-10.md`
- 4.0.10 → 4.1.3: `property-appendix-diff-4-0-10-to-4-1-3.md`
- 4.1.3 → 4.2.0: `property-appendix-diff-4-1-3-to-4-2-0.md`

They must not be relabelled as exact selected-route patch comparisons:

- 3.5.16 → 4.0.11
- 4.0.11 → 4.1.4
- 4.1.4 → 4.2.1

Each route comparison has three review dimensions: added keys, removed keys and changed displayed defaults. All nine exact-route review units therefore remain **NOT-COVERED**. This is an evidence limitation, not a claim that no changes occurred.

## How to close the gap

1. Retrieve the exact-version Antora aggregate-content ZIP for each release from the official publication location, or build the official Spring Boot source tag and run its documentation-generation tasks.
2. Extract the generated `configuration-properties` partials for each version and preserve the exact tag, artifact URL, retrieval date, content hash and build/source provenance.
3. Parse property names and displayed defaults from the generated partials. Compare 3.5.16 → 4.0.11, 4.0.11 → 4.1.4 and 4.1.4 → 4.2.1 independently.
4. Produce one evidence report per route with separate added-key, removed-key and changed-default sections. Manually inspect ambiguous or duplicate entries.
5. Keep application-specific metadata, dynamic `Environment`/`@Value` lookups, third-party contributions and runtime bindings as separate inventory obligations. The published appendix is not exhaustive.
6. Do not infer patch-level results from the preceding patch's appendix, a BOM, release notes or synthetic-JAR tests.
7. Until generated exact-version property rows are compared and reviewed, preserve all nine units as NOT-COVERED and keep readiness PARTIAL.

**Validation boundary:** exact-tag appendix entry points and official documentation-generation mechanisms have been verified. The generated aggregate-content ZIPs were not retrieved, no exact-route property-row diff was produced, and no application classpath was available. The nine units remain open; no coverage increase is justified.
