# Maven Parent-First Migration Workflow

## Determine the build topology

A root pom.xml can be:
- a parent POM inherited by children;
- an aggregator listing modules;
- both parent and aggregator;
- a build-only root that is not inherited by every module.

Do not assume every repository has one conventional parent. Trace each module's parent relationship and reactor membership.

## Parent POM analysis

Inspect:
- parent and spring-boot-starter-parent version.
- Imported spring-boot-dependencies BOM and any additional BOMs.
- properties, including Java and Spring version properties.
- dependencyManagement and direct dependency overrides.
- build/pluginManagement and active plugins.
- Maven profiles, repositories, plugin repositories and distribution management.
- Compiler, Surefire, Failsafe, Enforcer, JaCoCo, Checkstyle, SpotBugs, flatten, shade, assembly and Spring Boot plugins.
- Module list, module ordering and reactor options.
- Parent inheritance differences and child overrides.

## Parent POM change stage

1. Establish clean working tree and baseline build.
2. Select one Spring Boot transition from the migration path.
3. Change only parent-level version/BOM/plugin/Java/build settings needed for that transition.
4. Keep Spring-managed dependencies under the Boot BOM unless there is a documented exception.
5. Check third-party BOM compatibility independently.
6. Resolve effective POM conflicts and plugin incompatibilities.
7. Run ./mvnw -N help:effective-pom if Maven Help Plugin is available; otherwise use an equivalent supported command.
8. Inspect dependency management and plugin versions. Run ./mvnw -N validate and a reactor validation/build appropriate to the parent structure.
9. Do not mass-update child source code at this stage.
10. Review the parent POM diff and record all child impacts.

## Parent gate

Parent POM is stabilized only when:
- Effective parent model resolves.
- Maven wrapper and JDK meet target requirements.
- Dependency/plugin management is coherent.
- No unresolved parent-level version conflict remains.
- Reactor model can be read and required validation passes.
- Review is complete and the parent gate record is written.

A full reactor compile may fail because child modules have not yet been migrated. If so, capture the exact failures and prove they are child-level migration work; do not call the parent phase fully green. The parent must still be reviewed and structurally validated before moving to the first module.

## Child module sequence

Create a dependency graph:
- Migrate shared libraries before their consumers.
- Migrate modules with no sibling dependencies first where practical.
- Follow the actual Maven reactor dependency order.
- If modules are coupled, identify the smallest safe unit; do not pretend independent module validation is possible.

For each module, follow module-gates.md. Update its own POM only after analyzing parent inheritance and local overrides. Run focused Maven commands with -pl <module> -am where appropriate, then the full reactor build after all modules pass.

## Maven commands (adapt to the repository)

- Wrapper/runtime: ./mvnw -v
- Effective POM: ./mvnw -N help:effective-pom
- Dependency tree: ./mvnw -pl <module> dependency:tree
- Focused build: ./mvnw -pl <module> -am clean verify
- Full build: ./mvnw clean verify

Use Windows wrapper equivalents when needed. Do not assume plugins are installed or commands are configured; check first.

## Do not

- Upgrade every child POM and source file in one bulk change.
- Override versions already managed by Boot without evidence.
- Remove a plugin because it fails before understanding its role.
- Skip a module because it is “only configuration”.
- Mark the parent complete merely because the POM parses.
