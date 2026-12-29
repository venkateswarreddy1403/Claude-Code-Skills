# Spring Boot Migration

A model-independent, offline-first migration skill for upgrading Spring Boot repositories to a user-selected target. The default target is Spring Boot 4.2.0.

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
6. The target is configurable; 4.2.0 is the default, not a synonym for the latest 4.2.x patch.

## Install/use

For Claude Code, copy this entire directory into a project's .claude/skills/ or the user's ~/.claude/skills/ directory. Keep the references directory alongside SKILL.md. Other Agent Skills-compatible clients can use the same folder where they support the Agent Skills format; discovery paths vary by client.

The skill is instruction and reference material. It does not itself install JDKs, run builds, or provide shell/Git access; the consuming agent must have suitable project tools and permissions.

## Knowledge freshness

The bundled version catalog and source register state the date through which release facts were verified. A model without web access must describe the catalog as a snapshot, not claim it knows the live latest release. Refresh the catalog and affected references when new Spring Boot releases or migration guides are published.
