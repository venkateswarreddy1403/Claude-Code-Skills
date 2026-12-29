# Migration Path Selection

## Core rule

Choose a path based on the application's exact starting version, not on the model's training cutoff or its guess about the latest release. Review every intervening feature-release migration guide and release notes even when the actual version change can be performed as a larger step.

## Recommended conservative paths

| Starting version | Recommended staging path to 4.2.0 |
|---|---|
| Spring Boot 1.x | latest suitable 1.x patch → suitable 2.x bridge (prefer 2.7.x) → 3.0.x → 3.5.x → 4.0.x → 4.1.x → 4.2.0 |
| Spring Boot 2.0–2.6 | latest patch of current 2.x feature line → 2.7.x → 3.0.x → 3.5.x → 4.0.x → 4.1.x → 4.2.0 |
| Spring Boot 2.7.x | latest suitable 2.7.x → 3.0.x → 3.5.x → 4.0.x → 4.1.x → 4.2.0 |
| Spring Boot 3.0–3.4 | latest patch of current 3.x feature line → 3.5.x → 4.0.x → 4.1.x → 4.2.0 |
| Spring Boot 3.5.x | latest suitable 3.5.x → 4.0.x → 4.1.x → 4.2.0 |
| Spring Boot 4.0.x | latest suitable 4.0.x → 4.1.x → 4.2.0 |
| Spring Boot 4.1.x | latest suitable 4.1.x → 4.2.0 |
| Spring Boot 4.2.x | If target is 4.2.0 and current is later, do not downgrade implicitly; ask whether the user intends 4.2.0 exactly or the latest 4.2 patch. |

The table is a conservative planning guide, not a guarantee that every application can jump directly between the named endpoints. For each omitted minor line, read its official release notes and migration instructions. If a release guide mandates an intermediate step, obey it.

## Why use 2.7 and 3.5 as bridges?

The official Spring Boot 3.0 migration guide recommends upgrading to the latest 2.7.x before crossing into Boot 3. The official Spring Boot 4.0 release notes recommend upgrading earlier 3.x applications to 3.5 before moving to Boot 4. These bridge releases reduce the number of simultaneous unknowns and provide a better baseline for dependency comparison.

## Per-stage planning algorithm

For each stage:
1. Record exact current and target patch versions.
2. Upgrade to the latest patch in the current feature line if that version is included in the catalog and the project can safely adopt it.
3. Build and test before crossing the feature boundary.
4. Read the current line's release notes from the current version through the target feature release; do not overlook intermediate minor notes.
5. Read the target release's official migration guide.
6. Check Java, Spring Framework, Jakarta EE, servlet container, build tool, Kotlin/Groovy and third-party compatibility.
7. Make one transition only, validate, and record results.
8. Proceed to the next transition only after the stage is stable.

## Version transition is not the same as module order

The migration path determines the Spring Boot version stage. The repository workflow determines the component order within each stage:
- Maven parent/aggregator POM first.
- Then one child module at a time in dependency-aware order.
- Each component passes its own change/review/validation/stabilization gate before the next component.
- Once the full repository is stable at one Spring Boot stage, begin the next stage.

For large repositories, do not upgrade the parent to the final target while modules are still being migrated through older intermediate stages unless the build structure explicitly supports that state. Prefer completing and validating each version stage across the repository before advancing to the next version stage. The parent remains the first component within each stage.

## No evidence, no guess

If the repository contains a starting version not represented by the references, or an intermediate migration guide is missing, stop and record the missing source. Do not fabricate a version path or infer breaking changes from a later guide.
