# Spring Ecosystem and Third-Party Compatibility

Spring Boot dependency management does not guarantee that every separately released Spring project, vendor integration or third-party starter is compatible with every Boot version.

## Projects to inventory when present
Spring Framework; Spring Security; Spring Data and individual stores; Spring Cloud and its release train; Spring Batch; Spring Integration; Spring for Apache Kafka; Spring AMQP; Spring for GraphQL; Spring Session; Spring Authorization Server; Spring Web Services; Spring LDAP; Spring Modulith; Spring gRPC or other separately released integrations; Micrometer/tracing; Hibernate/Jakarta Persistence; Jackson; database drivers/migration tools; messaging brokers/clients; cloud SDKs/starters; observability agents/exporters; Testcontainers and container tooling.

This is an inventory prompt, not a claim that every project is managed by Boot or required by every application.

## Compatibility verification
For each technology actually used:
1. Identify exact current artifact and version.
2. Identify version managed by target Boot BOM, if any.
3. Determine whether artifact is independently released or managed by a separate BOM/release train.
4. Read official compatibility matrix/release notes for exact target line.
5. Check Java, Spring Framework, Jakarta and servlet requirements.
6. Check removed packages/APIs/starters/auto-configurations/test support.
7. Check broker/server/database minimums and wire-protocol compatibility.
8. Check custom integration code for internal API dependencies.
9. Record evidence and uncertainty.
10. Compile and run representative integration tests.

## Special caution: Spring Cloud
Spring Cloud is released on its own train and must be checked against its published Boot compatibility information. Do not select a Cloud train by guessing from a Boot version. If the exact Boot target is not listed as compatible, do not force overrides; stop and present supported options.

## Compatibility outcome
- VERIFIED-COMPATIBLE: official matrix supports the exact combination.
- BUILD-VALIDATED: actual build/test confirms basic integration, but does not replace vendor support.
- CONDITIONAL: depends on a feature/configuration not confirmed.
- UNSUPPORTED: official source says incompatible or required API/runtime unavailable.
- UNKNOWN: no reliable evidence found.

"Build passes" is not synonymous with "vendor-supported".