# Configuration and Property Migration Reference

This guide defines how to inspect and migrate Spring Boot configuration. Exact property names and changes must come from version-specific release references.

## Configuration sources to inspect

Search application.properties and YAML; profile-specific files; config imports and config trees; environment variables and JVM properties; command-line arguments; deployment manifests; Helm charts; Kubernetes ConfigMaps/Secrets; container environment; external configuration repositories and mounted files where accessible; @ConfigurationProperties classes and metadata; @Value and Environment lookups; @PropertySource; test properties; @DynamicPropertySource; CI/CD variables; Docker Compose and platform manifests.

Do not assume the agent can inspect external secret stores or deployment platforms. Record inaccessible sources as out-of-scope and request sanitized configuration when needed.

## Discover properties from the actual application classpath

The published Spring Boot application-properties appendix is a useful discovery aid, not a complete registry of every property available to an application. Additional properties can be contributed by Spring portfolio modules, third-party JARs and application code. Never use an appendix-only comparison as proof that the application's configuration surface is fully covered.

For each source and target build, inspect the resolved runtime and test classpaths and collect the following evidence where available:

1. Extract every `META-INF/spring-configuration-metadata.json` resource from resolved JARs. Preserve the owning artifact coordinates and version for every group, property, deprecation and default-value record.
2. Compare source and target metadata by fully qualified property name. Report added, removed, deprecated, renamed (only when an official replacement is documented), type-changed and default-changed entries separately.
3. Inspect application-owned `@ConfigurationProperties` types, `@Value` expressions, `Environment.getProperty` calls, Binder usage and custom metadata. Metadata files do not reliably represent every dynamic lookup.
4. Where Actuator is available, inspect `configprops` in a secured, non-production environment to confirm what is actually bound at runtime. Do not expose the endpoint publicly or capture secret values.
5. Reconcile metadata findings with every active profile, environment variable, deployment manifest and external configuration source that the repository can access.
6. Record unresolved metadata gaps, absent metadata files and dependencies that contribute properties dynamically. Do not mark them NOT-APPLICABLE without evidence.

A metadata diff is a discovery mechanism, not a substitute for official release notes: metadata can omit semantic changes, conditional behavior and properties created dynamically. For each migration-sensitive finding, retain the exact artifact/version, source evidence and a behavior test.

### Maven-first extraction example

Resolve the actual classpath before comparing metadata; do not compare only the Boot BOM:

```bash
./mvnw -q -DincludeScope=runtime dependency:build-classpath -Dmdep.outputFile=target/runtime-classpath.txt
```

Extract matching metadata resources from each resolved JAR with a small local script or archive inspection tool. For multi-module builds, repeat per deployable module and preserve module identity. Use the repository's wrapper and dependency-plugin version; if the command is unsupported, inspect the effective POM and resolved dependency tree instead.

### Gradle extraction example

Use the actual runtime classpath of each deployable project, not only the version catalog:

```bash
./gradlew :app:dependencies --configuration runtimeClasspath
```

Inspect resolved JARs on that configuration for the metadata resources. Repeat for each deployable module and relevant test runtime classpath. Adapt `:app:` to the discovered project path; never assume the module name.


### Reproducible metadata comparison (Maven-first)

The repository includes `scripts/compare-configuration-metadata.py`. It compares the `properties` entries from every `META-INF/spring-configuration-metadata.json` found on two resolved classpaths and writes a CSV with source/target artifact names, inferred versions, property types, metadata source types, defaults and deprecation metadata. Run its standard-library regression tests from the skill directory before using it:

```bash
python3 -m unittest discover -s tests -v
```

The tests use synthetic JAR fixtures; they validate the tool's mechanics, not the correctness or completeness of any real application's resolved dependencies.

First generate one classpath file for each exact endpoint. For Maven, run this from each checked-out source/target worktree and repeat per deployable module:

```bash
./mvnw -q -DincludeScope=runtime dependency:build-classpath -Dmdep.outputFile=target/runtime-classpath.txt
```

Copy the resulting file to a route-specific evidence directory, for example `evidence/3.5.16-runtime-classpath.txt` and `evidence/4.0.11-runtime-classpath.txt`. Do not overwrite one endpoint's file with the other. Then run:

```bash
python3 scripts/compare-configuration-metadata.py \
  --source-classpath evidence/3.5.16-runtime-classpath.txt \
  --target-classpath evidence/4.0.11-runtime-classpath.txt \
  --output evidence/metadata-3.5.16-to-4.0.11.csv
```

Repeat for 4.0.11 → 4.1.4 and 4.1.4 → 4.2.1. Keep the exact wrapper, effective POM, dependency tree, classpath files, script version/commit and generated CSV together as evidence. For multi-module repositories, repeat per deployable module; do not merge module classpaths and lose module identity.

For Gradle, use the actual `runtimeClasspath` files of each deployable project. A dependency report (`:module:dependencies`) is useful provenance but is not itself a classpath file. Generate a newline-delimited file from the resolved configuration, preserving the exact project and variant, then pass it to the same script. Do not infer file paths from dependency-report text.

The script deliberately does not infer renamed properties. A rename requires an official replacement statement and manual review. It separately flags contributing-artifact and source-type changes as well as type, default and deprecation changes. Duplicate contributors are retained as joined values in the CSV; inspect them rather than selecting one arbitrarily. A missing metadata resource is reported as a warning, not proof that an artifact has no configuration properties.

**Evidence boundary:** this tool compares packaged metadata available on the supplied classpaths. It cannot discover dynamic `Environment` lookups, every `@Value`, custom binders, conditional semantics, configuration imported from inaccessible systems, or behavior changes not represented in metadata. It is a discovery/diff aid, not a substitute for release notes, source inspection, application property inventory or behavior tests.

Official format reference: https://docs.spring.io/spring-boot/4.2/specification/configuration-metadata/format.html. Spring documents that metadata is primarily generated from `@ConfigurationProperties` and may also be supplemented manually: https://docs.spring.io/spring-boot/4.2/specification/configuration-metadata/index.html and https://docs.spring.io/spring-boot/4.2/specification/configuration-metadata/annotation-processor.html.

## Property migration procedure

1. Extract property keys and their sources, retaining profile/environment context.
2. Normalize aliases and environment-variable forms without losing original spelling.
3. Compare keys against every applicable source-to-target property record.
4. Classify each match: unchanged, renamed, deprecated, removed, default changed, type changed, accepted-values changed, binding changed or unknown.
5. Check old/new defaults, units, relaxed binding, validation and conditional activation.
6. Check whether old and new names coexist temporarily or are mutually exclusive.
7. Update canonical source configuration and all deployment/test copies under repository control.
8. Add tests proving effective values for active profiles.
9. Remove temporary migration tooling after findings are resolved.
10. Search again for old keys and report remaining references.

## Required property change record

| Field | Required detail |
|---|---|
| Old key | Exact key, including prefix |
| New key | Exact replacement, or "none documented" |
| Change release | Exact release/patch |
| Lifecycle | Active / deprecated / removed |
| Old default | Exact value or "not stated" |
| New default | Exact value or "not stated" |
| Type/units | Before and after |
| Accepted values | Before and after |
| Scope | Profile/environment/source |
| Detection | Search pattern or runtime diagnostic |
| Migration | Exact update steps |
| Validation | Test proving effective behavior |
| Evidence | Official URL and section |

## Environment variable mapping

When a property is renamed, check its environment-variable form, uppercase/underscore mapping, deployment manifests and stale variables that could override the new key. Validate the resolved property safely; never print secrets.

## spring-boot-properties-migrator

Use only when the exact Boot version supports it and the relevant migration guide recommends it. Add temporarily with the correct coordinate/scope; run startup or representative context tests; treat diagnostics as assistance, not proof that all external sources were inspected; resolve findings in maintained configuration; re-run tests; remove the migrator before final packaging unless exact official guidance says otherwise.

## Safety rules

Never log secrets. Never replace an unknown property with a guessed similar name. Do not change operational defaults without assessing behavior and obtaining approval where production behavior may change. Treat actuator exposure, security, CORS, CSRF, TLS, forwarded headers, cookies, sessions and management ports as security-sensitive. If property provenance or precedence is unclear, stop and request effective configuration or safe diagnostics.

## Verify exact-version property-appendix evidence

Do not trust the requested documentation URL path or HTTP 200 response alone. Record the requested URL, HTTP status, final URL and returned page metadata. If the returned version differs from the requested patch, the page is not exact-patch evidence.

For the route 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1, see `transitions/property-appendix-version-resolution-audit.md`. The exact Spring Boot Git tags and appendix source entry points exist for all four route endpoints. However, the appendix entry points reference generated Antora partials. Spring Boot generates those partials from aggregated configuration metadata during its documentation build and packages generated content through the Antora aggregate-content ZIP. The generated property rows are not contained in the checked-in entry-point files.

Therefore, close exact-route appendix review units only after retrieving the exact-version generated content ZIPs or building the corresponding official source tags and generating the appendix. Compare the generated rows separately for added keys, removed keys and changed defaults on each route. Preserve the tag, generated artifact/build provenance, content hashes and comparison output.

The exact-tag source discovery improves provenance but does not itself complete the nine comparisons. Existing adjacent-patch appendix diffs remain discovery baselines only. Until exact-version generated property rows are compared and reviewed, leave the nine units NOT-COVERED and readiness PARTIAL. If exact generated content cannot be obtained, use the actual application's source/target resolved classpaths as an additional application-specific evidence path; do not manufacture exact appendix results from the BOM or adjacent-patch documentation.
