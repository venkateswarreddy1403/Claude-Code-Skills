# Spring Boot Migration

A model-independent, offline-first migration skill for upgrading Spring Boot repositories to a user-selected target. The default target is Spring Boot 4.2.1.

## Contents

- SKILL.md — migration agent instructions and mandatory execution gates.
- references/version-catalog.md — release lines, exact target policy and knowledge freshness.
- references/migration-paths.md — recommended staged paths.
- references/compatibility-matrix.md — platform/build compatibility.
- references/releases-2x.md, releases-3x.md, releases-4x.md — release-line context.
- references/transitions/ — transition-specific migration notes.
- references/maven-parent-first.md — Maven parent-first process.
- references/gradle-workflow.md — Gradle equivalent.
- references/module-gates.md — mandatory one-module-at-a-time gates.
- references/final-validation.md — repository acceptance.
- references/troubleshooting.md — failure diagnosis.
- references/source-register.md — official source provenance.

## Design principles

1. The model must use bundled references instead of its own potentially stale knowledge.
2. Maven is the primary workflow; Gradle is supported.
3. The parent/root build is stabilized before child modules.
4. Each module is changed, reviewed, validated and stabilized before the next module.
5. No unsupported compatibility assumptions, warning suppression or false test claims.
6. The target is configurable; 4.2.1 is the default, not a synonym for the latest 4.2.x patch.

## Install/use

For Claude Code, copy this entire directory into a project's .claude/skills/ or the user's ~/.claude/skills/ directory. Keep the references directory alongside SKILL.md. Other Agent Skills-compatible clients can use the same folder where they support the Agent Skills format; discovery paths vary by client.

The skill is instruction and reference material. It does not itself install JDKs, run builds, or provide shell/Git access; the consuming agent must have suitable project tools and permissions.

## Knowledge freshness

The bundled version catalog and source register state the date through which release facts were verified. A model without web access must describe the catalog as a snapshot, not claim it knows the live latest release. Refresh the catalog and affected references when new Spring Boot releases or migration guides are published.


## Expanded offline knowledge base

The references directory is the primary migration knowledge base. Before applying changes, the agent must read the documentation coverage status and the release/transition references for every intervening feature line.

Additional technical references:
- documentation-coverage.md — evidence labels, completeness requirements and change-record format.
- release-reference-template.md — standard structure for every new release snapshot.
- configuration-property-migration.md — property inventory, environment mapping and migrator workflow.
- dependency-and-bom-migration.md — dependency graph, BOM and build plugin review.
- spring-ecosystem-compatibility.md — independently versioned Spring projects and third-party integrations.
- testing-and-runtime-validation.md — behavioral regression and runtime checks.
- maven-gradle-versioned-checklist.md — version-specific Maven and Gradle checks.

## Offline guarantee and limits

The skill does not require the consuming model to retrieve Spring documentation at migration time. Local references are used first and are mandatory. A source URL is provenance, not an offline copy. Any uncovered release or topic must remain an explicit gap; the agent must not fill it from memory.

The knowledge base aims for comprehensive migration-relevant coverage using original explanations and examples. It is not a verbatim mirror of Spring's copyrighted documentation. A release is migration-ready only when its coverage record says so and its evidence checklist has been completed.

## Accuracy policy

A successful build validates only the tested project/build path. It does not prove that every integration is officially supported or that every behavior has been covered. The agent must record PASS, FAIL, BLOCKED, SKIPPED and NOT-RUN distinctly.

## Expanded offline knowledge base

The references directory is the primary migration knowledge base. Before applying changes, the agent must read release-coverage-status.md and documentation-coverage.md, then inspect the release and transition references for every intervening feature line.

Additional technical references:
- documentation-coverage.md — evidence labels, completeness requirements and change-record format.
- release-coverage-status.md — honest per-release status; identifies lines that remain incomplete.
- release-reference-template.md — standard structure for every new release snapshot.
- configuration-property-migration.md — property inventory, environment mapping and migrator workflow.
- dependency-and-bom-migration.md — dependency graph, BOM and build plugin review.
- spring-ecosystem-compatibility.md — independently versioned Spring projects and third-party integrations.
- testing-and-runtime-validation.md — behavioral regression and runtime checks.
- maven-gradle-versioned-checklist.md — version-specific Maven and Gradle checks.

## Offline guarantee and limits

The skill does not require the consuming model to retrieve Spring documentation at migration time. Local references are mandatory. A source URL is provenance, not an offline copy. Any uncovered release or topic remains an explicit gap; the agent must not fill it from memory.

The knowledge base aims for comprehensive migration-relevant coverage using original explanations and examples. It is not a verbatim mirror of Spring's copyrighted documentation. A release is migration-ready only when its coverage record says so and its evidence checklist has been completed.

## Accuracy policy

A successful build validates only the tested project/build path. It does not prove that every integration is officially supported or that every behavior has been covered. Record PASS, FAIL, BLOCKED, SKIPPED and NOT-RUN distinctly.