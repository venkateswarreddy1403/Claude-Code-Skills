# Migration Troubleshooting Guide

Diagnose from the first meaningful error and the exact transition stage. Do not apply random dependency overrides.

## Dependency resolution and linkage

Symptoms: Could not resolve artifact, NoSuchMethodError, ClassNotFoundException, NoClassDefFoundError, duplicate classes.

Checks:
- Inspect effective POM/dependency insight and identify who introduced the version.
- Check for manually pinned Spring Framework modules that conflict with the Boot BOM.
- Verify third-party library compatibility with target Spring Framework and Jakarta generation.
- Check old/new group IDs and starter/module renames.
- Check duplicate Jackson 2/Jackson 3 or Java EE/Jakarta APIs.
- Align Spring Cloud and Spring portfolio release trains.

Do not fix by forcing the newest version of every dependency. Prefer a compatible dependency set.

## javax.* / jakarta.* errors

- Identify the specification and artifact involved.
- Replace Jakarta EE API imports/dependencies where required.
- Do not blanket-replace all javax packages; Java SE and unrelated APIs may remain under javax.
- Inspect generated sources, XML descriptors, persistence mappings, validation annotations, servlet filters and third-party libraries.
- Ensure servlet container and API versions align.

## Boot 4 modularization / missing auto-configuration

- Identify the missing class/auto-configuration and its owning Boot module.
- Review Boot 4 starter/module mapping.
- Add the specific starter or module required; do not add the entire classpath without understanding its effect.
- Update package imports and custom auto-configuration metadata.
- Review AutoConfiguration.imports and conditional configuration.

## Jackson 3 migration failures

- Identify whether code expects Jackson 2 or Jackson 3 types.
- Review package and group changes, custom serializers/deserializers, mapper beans, annotations and property names.
- Do not mix incompatible mapper types.
- Test JSON wire compatibility with representative fixtures.
- Use transitional Jackson 2 compatibility only when explicitly supported and document its removal plan.

## Test failures

- Check whether test support moved to a dedicated Boot test module/starter.
- Review @SpringBootTest auto-configuration changes.
- Replace removed Boot mock annotations with supported Spring Framework Mockito annotations where applicable.
- Preserve assertion strength; do not skip or delete tests to obtain a green build.
- Compare with the pre-migration baseline before assigning cause.

## Configuration property failures

- Use the properties migrator temporarily if supported for the target transition.
- Resolve each diagnostic in the application's actual source configuration.
- Review environment/profile-specific property sources.
- Remove the migrator after migration.
- Do not leave runtime property translation as a permanent substitute for updating configuration.

## Runtime behavior changes

Investigate changed defaults for path matching, forwarded headers, actuator exposure/sanitization, health probes, session stores, batch metadata, HTTP clients, serialization and logging. Add regression tests for the behavior, not just startup checks.

## Build plugin and wrapper failures

- Confirm JDK used by Maven/Gradle, not only java -version.
- Verify wrapper and plugin compatibility independently.
- Inspect pluginManagement and child overrides.
- Upgrade only plugins that block the selected target; avoid unrelated build modernization.
- Preserve CI equivalence and wrapper checksums.

## Stop rule

If the local knowledge pack does not document the observed change or a dependency's compatibility cannot be established, stop and report the gap. A model without web access must not fill missing release knowledge with a guess.
