# Configuration and Property Migration Reference

This guide defines how to inspect and migrate Spring Boot configuration. Exact property names and changes must come from version-specific release references.

## Configuration sources to inspect

Search application.properties and YAML; profile-specific files; config imports and config trees; environment variables and JVM properties; command-line arguments; deployment manifests; Helm charts; Kubernetes ConfigMaps/Secrets; container environment; external configuration repositories and mounted files where accessible; @ConfigurationProperties classes and metadata; @Value and Environment lookups; @PropertySource; test properties; @DynamicPropertySource; CI/CD variables; Docker Compose and platform manifests.

Do not assume the agent can inspect external secret stores or deployment platforms. Record inaccessible sources as out-of-scope and request sanitized configuration when needed.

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