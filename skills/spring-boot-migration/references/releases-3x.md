# Spring Boot 3.x Release-Line Reference

## Feature lines covered

Spring Boot 3.x feature releases are:
- 3.0
- 3.1
- 3.2
- 3.3
- 3.4
- 3.5

Review release notes for every intervening feature line. Patch releases must also be reviewed for fixes, security advisories, dependency updates and known regressions relevant to the application.

## Major platform baseline

Spring Boot 3.0 introduced the Spring Framework 6 generation and requires Java 17 or later. It moved Jakarta EE APIs to the Jakarta EE 10 generation; Jakarta EE packages use jakarta.* rather than the former Java EE javax.* namespace for those specifications.

Important areas to inspect:
- Servlet and web APIs, validation, persistence and other Jakarta EE dependencies.
- Spring Framework 6 behavior changes.
- Spring Security 6 migration, including filter-chain and authorization behavior.
- Hibernate 6 and Spring Data compatibility.
- HTTP client dependency changes (for example Apache HttpClient 5 coordinates).
- Actuator endpoint names, exposure and sanitization defaults.
- Micrometer Observation replacing older instrumentation extension points.
- Auto-configuration registration metadata.
- Configuration property changes.
- Third-party starters and Spring Cloud release-train alignment.

## Intermediate 3.x lines

For a repository on 3.0–3.4:
- Read the official release notes for each intervening minor line.
- Resolve deprecations before the next feature line removes them.
- Review dependency management changes rather than manually upgrading individual Spring dependencies.
- Keep Java and build tooling aligned with the target line.
- Prefer the latest suitable 3.5.x patch as the bridge to 4.0.

## 3.5 as the bridge to Spring Boot 4

The official Spring Boot 4.0 release notes recommend upgrading applications on earlier 3.x lines to 3.5 before moving to 4.0. The 4.0 migration guide also instructs users to start from the latest 3.5.x version and review 3.x deprecations because deprecated classes, methods and properties are removed in 4.0.

## Official references

- Upgrading: https://docs.spring.io/spring-boot/3.5/upgrading.html
- Spring Boot 3.0 migration guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide
- Spring Boot 4.0 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes
- Releases: https://github.com/spring-projects/spring-boot/releases

This file is an orientation and checklist. It does not claim to enumerate every API/property change in every 3.x patch. The agent must consult the official version-specific release notes included in the local knowledge pack for each transition.


## Completeness warning

This reference is an orientation guide. The detailed 3.1–3.5 highlights in transitions/3x-minor-lines.md are curated migration-sensitive items, not a full enumeration of every release-note entry or patch change. Do not mark 3.x as MIGRATION-READY until each release line has passed the documentation-coverage.md checklist.

For each exact transition, expand and verify:
- All breaking and behavior changes, not only API removals.
- Full deprecated/removed API and configuration lists.
- Managed dependency changes and dependencies removed from management.
- Maven/Gradle plugin and wrapper changes.
- Security, web, data, messaging, actuator, test and deployment changes.
- All relevant patch fixes and security updates.

Use exact-version sources and retain a source link/section per material change.