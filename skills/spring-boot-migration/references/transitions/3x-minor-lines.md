# Transitions Within Spring Boot 3.x

## Covered feature releases

3.0 → 3.1 → 3.2 → 3.3 → 3.4 → 3.5.

This document is a routing checklist, not a substitute for the release notes of each feature line. The consuming agent must review each intervening feature release and applicable patch notes. Do not infer that a minor release is behavior-neutral.

## Required procedure for each minor transition

For each 3.n → 3.(n+1) stage:
1. Move to the latest suitable patch of the current feature line, if catalogued.
2. Run baseline compile/tests and record existing failures.
3. Read the official release notes for the target minor release and the skipped patch notes relevant to the application.
4. Search the repository for deprecated APIs/properties identified by the source notes.
5. Compare Boot-managed dependency versions; avoid manually pinning Spring Framework modules.
6. Check Spring Cloud release-train and third-party integration compatibility.
7. Update build and configuration only for this transition.
8. Review the diff, run tests and validate runtime behavior.
9. Do not start the next minor transition until the current one is stable.

## Areas that require repeated review

- Java baseline and compiler/toolchain compatibility.
- Spring Framework, Security, Data, Integration, Batch and Cloud compatibility.
- Spring MVC/WebFlux behavior and server defaults.
- Actuator, Micrometer metrics, tracing and observability.
- Hibernate, database drivers, Flyway and Liquibase.
- Kafka, AMQP, Pulsar and other messaging clients.
- Configuration property renames/removals and binding behavior.
- Maven/Gradle plugins, test libraries and test auto-configuration.
- Native-image/AOT support and container buildpacks.
- Deprecations introduced in one minor line that may be removed in a later major line.

## 3.5 bridge requirement

Before Spring Boot 4.0, stabilize on a suitable latest 3.5.x patch. The official 4.0 release notes recommend upgrading earlier 3.x applications to 3.5 before moving to 4.0.

## Official reference points

- Current 3.5 upgrading page: https://docs.spring.io/spring-boot/3.5/upgrading.html
- Release notes and tags: https://github.com/spring-projects/spring-boot/releases
- 4.0 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes

If an exact 3.x transition's detailed changes are not captured in this offline pack, the skill must report the missing evidence and not invent a version-specific change list.
