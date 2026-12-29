# Official property-appendix version-resolution audit

**Retrieved:** 2026-12-30  
**Purpose:** verify whether Spring's official application-properties appendix URLs actually serve the exact patch versions in the selected migration route.

## Results

| Requested endpoint | HTTP result | Version in returned page metadata | Canonical/versioned page | Exact requested patch served? |
|---|---:|---|---|---|
| [Boot 3.5.16 appendix](https://docs.spring.io/spring-boot/3.5.16/appendix/application-properties/index.html) | 200 | 3.5.16 | `https://docs.spring.io/spring-boot/3.5/appendix/application-properties/index.html` | Yes, metadata identifies 3.5.16 |
| [Boot 4.0.11 appendix](https://docs.spring.io/spring-boot/4.0.11/appendix/application-properties/index.html) | 200 | 4.0.10 | `https://docs.spring.io/spring-boot/4.0/appendix/application-properties/index.html` | **No** |
| [Boot 4.1.4 appendix](https://docs.spring.io/spring-boot/4.1.4/appendix/application-properties/index.html) | 200 | 4.1.3 | `https://docs.spring.io/spring-boot/4.1/appendix/application-properties/index.html` | **No** |
| [Boot 4.2.1 appendix](https://docs.spring.io/spring-boot/4.2.1/appendix/application-properties/index.html) | 200 | 4.2.0 | `https://docs.spring.io/spring-boot/4.2/appendix/application-properties/index.html` | **No** |

The three later requested patch URLs returned HTTP 200, but HTTP success alone is not version proof. The returned page metadata identifies the preceding patch version. The canonical page URL is a release-line URL and does not establish that the requested patch-specific appendix was served.

## Existing appendix diffs and their evidence boundary

The local appendix comparisons remain useful discovery baselines:

- 3.5.16 → 4.0.10: `property-appendix-diff-3-5-16-to-4-0-10.md`
- 4.0.10 → 4.1.3: `property-appendix-diff-4-0-10-to-4-1-3.md`
- 4.1.3 → 4.2.0: `property-appendix-diff-4-1-3-to-4-2-0.md`

They must not be relabelled as the selected route's exact patch comparisons:

- 3.5.16 → 4.0.11
- 4.0.11 → 4.1.4
- 4.1.4 → 4.2.1

Each route comparison has three review dimensions: added keys, removed keys and changed displayed defaults. All nine exact-route review units therefore remain **NOT-COVERED**. This is an evidence limitation, not a claim that no changes occurred.

## How to close the gap safely

1. Prefer an official source whose returned metadata explicitly identifies the exact requested patch. Record the requested URL, HTTP status, final URL, `version`, `versioned-url`, `canonicalUrl`, retrieval date. Add a content hash when the full response body is retained.
2. If exact patch appendices are not published, use actual source and target application builds. Resolve each deployable module's runtime classpath at the exact patch, extract all packaged `META-INF/spring-configuration-metadata.json` resources and retain artifact coordinates, versions, classpath files and generated comparison CSV.
3. Keep application-owned `@ConfigurationProperties`, dynamic `Environment`/`@Value` lookups, third-party contributions and runtime bindings as separate inventory obligations. Packaged metadata is not exhaustive.
4. Do not infer a patch-level result from the preceding patch's appendix, the BOM, release notes or a synthetic-JAR test.
5. Until matching evidence exists, preserve the nine units as NOT-COVERED and keep the route PARTIAL.

## Official sources

- [Spring Boot 3.5.16 application-properties appendix](https://docs.spring.io/spring-boot/3.5.16/appendix/application-properties/index.html)
- [Spring Boot 4.0.11 application-properties appendix](https://docs.spring.io/spring-boot/4.0.11/appendix/application-properties/index.html)
- [Spring Boot 4.1.4 application-properties appendix](https://docs.spring.io/spring-boot/4.1.4/appendix/application-properties/index.html)
- [Spring Boot 4.2.1 application-properties appendix](https://docs.spring.io/spring-boot/4.2.1/appendix/application-properties/index.html)
- [Spring Boot configuration metadata format](https://docs.spring.io/spring-boot/4.2/specification/configuration-metadata/format.html)

**Validation boundary:** these are official documentation-page retrievals and metadata checks. No application classpath was available in this repository-only review, and no exact-route application metadata CSV was generated.
