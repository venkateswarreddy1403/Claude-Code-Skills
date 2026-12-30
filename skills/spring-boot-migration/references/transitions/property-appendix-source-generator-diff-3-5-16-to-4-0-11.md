# Spring Boot 3.5.16 → 4.0.11 property appendix generator source comparison

**Scope:** first major migration jump only. This report compares the exact release-tag implementation of the official active configuration-property appendix generator.

**Source tags**
- Spring Boot 3.5.16: `v3.5.16` — `0566f6933049aca6bc5ffc6d559fffade9cd2e0c`
- Spring Boot 4.0.11: `v4.0.11` — `f82d519597fecc5fe1338865a5c0643061fdfcca`

## Sources inspected

- [3.5.16 DocumentConfigurationProperties.java](https://github.com/spring-projects/spring-boot/blob/v3.5.16/buildSrc/src/main/java/org/springframework/boot/build/context/properties/DocumentConfigurationProperties.java)
- [4.0.11 DocumentConfigurationProperties.java](https://github.com/spring-projects/spring-boot/blob/v4.0.11/buildSrc/src/main/java/org/springframework/boot/build/context/properties/DocumentConfigurationProperties.java)
- [3.5.16 Snippets.java](https://github.com/spring-projects/spring-boot/blob/v3.5.16/buildSrc/src/main/java/org/springframework/boot/build/context/properties/Snippets.java)
- [4.0.11 Snippets.java](https://github.com/spring-projects/spring-boot/blob/v4.0.11/buildSrc/src/main/java/org/springframework/boot/build/context/properties/Snippets.java)
- [3.5.16 documentation build](https://github.com/spring-projects/spring-boot/blob/v3.5.16/spring-boot-project/spring-boot-docs/build.gradle)
- [4.0.11 documentation build](https://github.com/spring-projects/spring-boot/blob/v4.0.11/documentation/spring-boot-docs/build.gradle)

## Confirmed generator-prefix differences

| Area | 3.5.16 generator | 4.0.11 generator | Source-level finding |
|---|---|---|---|
| Core | No `spring.persistence` prefix | Adds `spring.persistence` | New documentation selection prefix |
| JSON | `spring.jackson`, `spring.gson` | Also accepts `spring.kotlinx.serialization.json` | New documentation selection prefix |
| Data | Accepts `spring.influx` and `spring.dao` | Does not list either; accepts `spring.persistence` | Generator classification changed |
| Other listed groups | Existing groups | Same groups in the inspected source | No additional prefix difference recorded in this comparison |

These are **generator-prefix differences**, not verified property-key additions or removals. A prefix being added or removed does not prove that any concrete property exists, disappeared, or changed its default. The exact metadata aggregate and generated rows are required to establish those results.

## Generator behavior relevant to the comparison

The two inspected `Snippets` implementations use the metadata files supplied to the task, filter properties by active/deprecated state, and write AsciiDoc snippets by configured prefixes. The active task is configured with `deprecated = false`. The generator also fails when active metadata properties remain unwritten after the configured snippets are processed.

Therefore, the comparison must not:
- Treat generator prefixes as property keys.
- Infer added/removed properties from prefix changes.
- Treat one Spring Boot JAR's metadata as the complete documentation input.
- Mix deprecated-property output into the active appendix comparison.
- Infer default-value changes from source-prefix differences.

## Evidence still required to finish this jump

The exact-tag documentation tasks have not been executed successfully in this environment. A local source checkout attempt could not resolve `github.com`, so no generated outputs or task input artifacts were obtained here.

To finish the 3.5.16 → 4.0.11 jump, obtain for both exact tags:
1. The resolved `configurationPropertiesMetadataAggregate.files` input list, including project paths or artifact coordinates.
2. Successful `documentConfigurationProperties` task logs.
3. The generated active appendix partials and their SHA-256 hashes.
4. A parsed comparison with separate added-key, removed-key and changed-displayed-default sections.
5. A manual review of all unmatched, grouped or unparsed rows.

Until those outputs are available and reviewed, all three review dimensions for this jump remain **NOT-COVERED**. This report records verified source-level findings only; it does not claim the property comparison is complete.

## Next step

Complete and validate this route's generated-output comparison before beginning 4.0.11 → 4.1.4. Do not work on the later routes as part of this pass.
