# Dependency and Deprecation Checklist

Use this for the parent build and every module.

## Dependencies
- [ ] Direct dependencies identified.
- [ ] Transitive dependencies inspected.
- [ ] Spring Boot BOM-managed dependencies aligned.
- [ ] No unnecessary Spring Framework version overrides.
- [ ] Spring Cloud release train verified independently.
- [ ] Third-party Spring integrations explicitly support target generation.
- [ ] Jakarta/Java EE dependencies are consistent.
- [ ] No duplicate or incompatible Jackson generations.
- [ ] Database drivers and ORM versions verified.
- [ ] Messaging clients and serialization libraries verified.
- [ ] Maven/Gradle plugins and annotation processors verified.
- [ ] Dependency convergence and duplicate classes checked where tooling exists.

## Deprecations and removals
- [ ] Deprecated Boot APIs identified for all transitions.
- [ ] APIs removed in the target version are replaced.
- [ ] Deprecated Spring Framework APIs reviewed.
- [ ] Deprecated configuration properties replaced.
- [ ] Deprecated starters/modules replaced.
- [ ] Deprecated Maven/Gradle plugin parameters replaced.
- [ ] Deprecated test APIs/annotations replaced.
- [ ] No compiler warnings were hidden or suppressed to create a false clean result.
- [ ] Third-party deprecations without replacements are documented as exceptions.

## Evidence
For each replacement, record:
- Original API/property/dependency.
- Deprecation/removal version.
- Replacement.
- Official source and version.
- Code/config files changed.
- Tests proving equivalent behavior.
- Any exception and its owner/follow-up.

Do not claim zero deprecations unless the scan scope, tools and result are recorded.
