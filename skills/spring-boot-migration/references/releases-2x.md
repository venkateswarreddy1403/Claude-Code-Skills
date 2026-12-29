# Spring Boot 2.x Release-Line Reference

## Feature lines covered

Spring Boot 2.x feature releases are:
- 2.0
- 2.1
- 2.2
- 2.3
- 2.4
- 2.5
- 2.6
- 2.7

For an application on any 2.x line, inspect the release notes for every feature line between the exact current version and the selected bridge version. Also inspect all patch notes for the exact line when security, bug-fix or dependency changes are relevant.

## Migration strategy

- Prefer moving to the latest suitable 2.7.x patch before crossing to 3.0.
- Do not treat 2.7 as a reason to skip reviewing earlier 2.x feature-release notes.
- Resolve deprecations reported in the 2.x line before moving to 3.0 because deprecated Boot APIs may be removed at the major boundary.
- Validate the current Java baseline and build plugins at every stage.
- Check Spring Cloud and other separately versioned Spring projects against their release-train compatibility matrix.

## Important 2.x-to-3.0 preparation

Spring Boot 2.7 introduced the AutoConfiguration.imports mechanism while retaining compatibility with the older spring.factories auto-configuration registration. This is important for custom starters and libraries.

Before crossing to 3.0:
- Remove use of Boot APIs deprecated in 2.x where replacements exist.
- Inventory all javax.* imports and Java EE dependencies, distinguishing Java SE packages (which may remain javax) from Jakarta EE APIs that must move to jakarta.
- Check Spring Security 5.8 migration preparation before Spring Security 6.
- Check ORM/Hibernate, validation, servlet, JPA, messaging, HTTP client and database-driver compatibility.
- Review property renames and removals.
- Check custom auto-configuration metadata and third-party starter compatibility.

## Release notes lookup

Official Spring Boot release notes are published by the Spring Boot project. The official upgrading documentation links to the project wiki and instructs users to review skipped release notes when more than one release behind.

- Upgrading documentation: https://docs.spring.io/spring-boot/3.5/upgrading.html
- Releases: https://github.com/spring-projects/spring-boot/releases
- 2.x-to-3.0 migration guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide

This file is an index and planning guide, not a replacement for every individual 2.x release note. The exact migration must be grounded in the corresponding release notes for all intervening feature and patch releases.


## Completeness warning

This reference is currently an orientation document, not a detailed offline snapshot of every 2.0–2.7 release. For a migration starting on any 2.x line, do not rely on the general checklist alone. Complete the release coverage table from documentation-coverage.md for each intervening feature line, and record patch notes for the exact source/bridge patches.

Topics requiring particular attention across older 2.x applications include Java/runtime compatibility, Spring Framework generation, Spring Security, configuration metadata and property changes, auto-configuration registration, servlet/container support, Hibernate/JPA, HTTP clients, actuator/metrics, build plugin behavior and third-party starters. The exact affected changes must be sourced per release rather than assumed to apply uniformly to all 2.x versions.