# Spring Boot Version Catalog

**Knowledge snapshot verified:** 2026-12-29  
**Default migration target:** 4.2.0  
**Later patch known in this snapshot:** 4.2.1

## Release-line inventory

| Major line | Feature/minor lines covered | Migration significance |
|---|---|---|
| 1.x | 1.0–1.5 | Legacy baseline; use the 1.x-to-2.x migration guide and modernize to a suitable 2.x bridge |
| 2.x | 2.0–2.7 | Java 8-era to Java 17-era transition; 2.7 is the recommended bridge before 3.0 |
| 3.x | 3.0–3.5 | Spring Framework 6, Java 17 baseline, Jakarta EE namespace and ecosystem updates |
| 4.x | 4.0, 4.1, 4.2 | Spring Framework 7 generation; 4.0 is a major modularization/Jackson 3/Jakarta EE 11 boundary |

This is a feature-line index, not an exhaustive table of every patch tag. Patch versions must be selected from the exact release notes or a separately refreshed catalog at the time the knowledge base is updated. Do not invent a patch version from memory.

## Verified target facts

- Spring Boot 4.2.0 GA was announced on 2026-11-19.
- Spring Boot 4.2.1 is listed in the official Spring Boot GitHub releases as the latest 4.2 patch observed on 2026-12-29.
- Spring Boot 4.2.0 requires Java 17 or later and Spring Framework 7.1.0 or later.
- The official system requirements list Maven 3.6.3 or later and Gradle 8.14+ (8.x) or 9.x.
- Spring Boot 4.2.0 is based on the 4.2 feature line. Do not assume all third-party integrations have compatible versions merely because Boot manages their dependencies.

## Target selection rules

1. If the user asks for the default target, use exactly **4.2.0**.
2. If the user asks for latest 4.2 patch according to this snapshot, use **4.2.1**.
3. If the user supplies another target, use that exact target only if the bundled references cover it.
4. If the user says “latest” but this catalog is stale or does not include a verified patch, explain the snapshot date and ask whether to use the latest catalogued version.
5. Never change a target silently.
6. Never use milestones, snapshots or release candidates for a production migration unless explicitly requested.

## How to interpret version numbers

Spring Boot uses MAJOR.MINOR.PATCH:
- Major transition (for example 3.x → 4.0): expect platform baselines, removed deprecated APIs and potentially broad source/build changes.
- Minor/feature transition (for example 4.1 → 4.2): review the release-specific migration notes, new features, deprecations and dependency upgrades.
- Patch transition (for example 4.2.0 → 4.2.1): normally focus on fixes, security fixes and dependency updates, but always inspect the patch release notes. Do not assume zero behavior changes.

Milestones and release candidates are pre-GA builds; exclude them from normal production upgrade paths.

## Refresh procedure

When updating this knowledge base:
1. Check the official Spring Boot releases page and release announcement.
2. Record exact version, GA date, source URL and checked date.
3. Update system requirements and dependency management facts.
4. Add the official migration guide and release notes for each new feature line.
5. Review all later patch notes for changed migration advice.
6. Update transition path examples and test scenarios.
7. Preserve historical facts; never overwrite old transition guidance with an unqualified current statement.

## Important limitation

A model operating offline cannot discover releases published after this snapshot. It must say so plainly. A repository maintainer should periodically refresh this catalog and bundled references from official sources.


## Documentation completeness status

This catalog lists release lines known to the repository; it does not assert complete migration coverage for every line or patch.

| Release family | Current local coverage status | Required next action |
|---|---|---|
| 2.0–2.7 | PARTIAL | Capture/review each feature release's official notes, relevant patch notes and dependency/system requirements |
| 3.0–3.5 | PARTIAL | Expand each feature line and compare all migration-sensitive topics against official release notes |
| 4.0–4.2 | PARTIAL | Complete exact release/patch coverage, including build plugins, properties, dependency changes and behavior changes |

The agent must consult documentation-coverage.md before migration. Do not infer that a line is complete from the existence of a releases-*.md file.

## Patch-level policy

Patch notes are not optional when the migration crosses a patch boundary or when the patch may affect security, dependencies, runtime behavior or a known project issue. Record exact patch versions reviewed. A feature-line document that summarizes only .0 release notes must not be treated as covering later patch releases.

For exact target selection, preserve the user's requested patch. "Latest" can only be resolved from a verified dated snapshot or a trusted live source; it must never be guessed.