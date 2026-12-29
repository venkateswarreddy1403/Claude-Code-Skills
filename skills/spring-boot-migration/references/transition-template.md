# Reusable Spring Boot Transition Reference Template

Use this template to document a transition from any Spring Boot release line A to release line B. Keep the official source links and checked date. Do not fill unknown sections from model memory.

# Transition: Spring Boot A → B

**Evidence checked:** YYYY-MM-DD  
**Source line:** A  
**Target line:** B  
**Official migration guide:** URL or “not published”  
**Official release notes:** URL  
**Patch notes reviewed:** exact versions / URLs

## Upgrade prerequisites

- Java baseline and toolchain changes.
- Spring Framework baseline.
- Maven/Gradle and plugin requirements.
- Jakarta EE / Servlet / container requirements.
- Required bridge release, if officially recommended.
- Third-party compatibility constraints.

## Breaking changes and removals

For each item include affected API/configuration/dependency, old behavior, target behavior, replacement, and official source.

## Deprecations

List:
- deprecations removed in this release;
- newly deprecated APIs/properties;
- supported replacements;
- items with no replacement.

## Dependency and plugin changes

Document Spring portfolio updates, BOM-managed changes, third-party compatibility, Maven/Gradle plugin changes and explicit overrides that require review.

## Configuration and behavior changes

Cover application properties, auto-configuration, web/server behavior, security, data access, messaging, serialization, observability, testing and deployment as relevant.

## Optional new capabilities

List only features relevant to assess. Clearly distinguish optional adoption from required migration work.

## Project inspection queries

Give concrete searches or build inspections that help an agent find affected code. Do not assume every application uses every component.

## Required validation

Specify exact tests/build checks needed to establish the transition is stable. Include test scenarios for changed behavior and compatibility.

## Acceptance criteria

- [ ] Exact source and target patch versions recorded.
- [ ] All mandatory removals and breaking changes addressed.
- [ ] Deprecations resolved or documented with approved exceptions.
- [ ] Java/build/dependency compatibility verified.
- [ ] Maven parent or Gradle root build gate passed.
- [ ] Every module completed its gate.
- [ ] Repository-level build, tests and smoke checks passed.
- [ ] Residual risks and source limitations documented.

## Official sources

- Migration guide:
- Release notes:
- System requirements:
- Related Spring project compatibility:
- Third-party compatibility:
