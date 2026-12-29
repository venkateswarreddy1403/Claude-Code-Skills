# Pre-Migration Checklist

Complete before changing any build or source file.

## Repository and baseline
- [ ] Confirm target version and exact patch.
- [ ] Confirm repository branch and clean/dirty working-tree state.
- [ ] Inventory every Maven POM or Gradle project, wrapper and build convention.
- [ ] Identify root parent/aggregator and every child module.
- [ ] Build sibling-module dependency graph and migration order.
- [ ] Record current Spring Boot, Java, Spring Framework and build-tool versions.
- [ ] Record current build/test commands and baseline results.
- [ ] Record known failures and existing warnings.

## Runtime and architecture
- [ ] Identify JAR/WAR packaging and embedded/external server.
- [ ] Identify Java runtime in local development, CI, containers and production.
- [ ] Identify Spring Cloud and separately versioned Spring portfolio projects.
- [ ] Inventory third-party Spring integrations and support status.
- [ ] Identify database, ORM, migration tool and JDBC/R2DBC drivers.
- [ ] Identify messaging systems, caches, session stores and external HTTP clients.
- [ ] Identify security configuration and identity providers.
- [ ] Identify Actuator, metrics, tracing, logging and health probes.
- [ ] Identify native image/AOT, Kotlin/Groovy and annotation processors.

## Compatibility and risk
- [ ] Check target Java and build-tool requirements.
- [ ] Check Servlet/container requirements.
- [ ] Check Jakarta namespace impact.
- [ ] Check Boot BOM and explicit dependency overrides.
- [ ] Check Maven/Gradle plugin compatibility.
- [ ] Check database schema and serialized-message compatibility.
- [ ] Check external API contracts and downstream consumers.
- [ ] Identify rollback and deployment constraints.

## Plan approval
- [ ] Read every relevant intervening release note.
- [ ] Read the target major migration guide.
- [ ] Record missing or incomplete offline references.
- [ ] Produce version-stage plan and risk register.
- [ ] Confirm no destructive or unrelated refactoring is included.
