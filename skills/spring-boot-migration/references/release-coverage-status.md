# Release-by-Release Documentation Coverage Status

**Status snapshot:** 2026-12-29  
**Overall knowledge-base status:** PARTIAL — do not describe the entire library as equivalent in completeness to the full official Spring documentation.

This is an honest inventory of the current repository state after the comprehensive-reference update. "File exists" does not mean "source set fully reviewed".

| Release line | Existing local reference | Current status | Required work before marking migration-ready |
|---|---|---|---|
| 2.0 | releases-2x.md | NOT-COVERED | Capture exact 2.0 release notes, requirements, BOM/plugin changes and migration-sensitive changes |
| 2.1 | releases-2x.md | NOT-COVERED | Capture exact 2.1 release notes and relevant patch notes |
| 2.2 | releases-2x.md | NOT-COVERED | Capture exact 2.2 release notes and relevant patch notes |
| 2.3 | releases-2x.md | NOT-COVERED | Capture exact 2.3 release notes and relevant patch notes |
| 2.4 | releases-2x.md | NOT-COVERED | Capture exact 2.4 release notes and relevant patch notes |
| 2.5 | releases-2x.md | NOT-COVERED | Capture exact 2.5 release notes and relevant patch notes |
| 2.6 | releases-2x.md | NOT-COVERED | Capture exact 2.6 release notes and relevant patch notes |
| 2.7 | releases-2x.md, transitions/2x-to-3x.md | PARTIAL | Expand full 2.7 release/patch coverage and bridge requirements |
| 3.0 | releases-3x.md, transitions/2x-to-3x.md | PARTIAL | Expand all migration guide sections, release notes, patch notes and domain changes |
| 3.1 | releases-3x.md, transitions/3x-minor-lines.md | PARTIAL | Review complete release notes, patch notes, BOM, plugins and property changes |
| 3.2 | releases-3x.md, transitions/3x-minor-lines.md | PARTIAL | Review complete release notes, patch notes, BOM, plugins and property changes |
| 3.3 | releases-3x.md, transitions/3x-minor-lines.md | PARTIAL | Review complete release notes, patch notes, BOM, plugins and property changes |
| 3.4 | releases-3x.md, transitions/3x-minor-lines.md | PARTIAL | Review complete release notes, patch notes, BOM, plugins and property changes |
| 3.5 | releases-3x.md, transitions/3x-minor-lines.md, transitions/3-5-to-4-0.md, transitions/3-5-to-4-0-detailed-inventory.md, transitions/config-property-diff-3-4-6-to-3-5-0.md, transitions/patch-notes-3-5.md, transitions/bom-diff-3-5-16-to-4-0-11.md, transitions/build-plugin-diff-3-5-to-4-0.md | PARTIAL | Added the 3.5.0 configuration changelog, 3.5.0–3.5.16 patch-note index and 3.5.16 → 4.0.11 BOM/build-plugin comparisons; still capture full patch issue/security detail and complete portfolio compatibility |
| 4.0 | releases-4x.md, transitions/3-5-to-4-0.md, transitions/3-5-to-4-0-detailed-inventory.md, transitions/bom-diff-3-5-16-to-4-0-11.md, transitions/config-property-diff-3-5-8-to-4-0-0.md, transitions/property-appendix-diff-3-5-16-to-4-0-10.md, transitions/release-notes-4-0.md, transitions/patch-notes-4-0.md, transitions/build-plugin-diff-3-5-to-4-0.md, transitions/ecosystem-compatibility-3-5-to-4-0.md | PARTIAL | Added official 3.5.8 → 4.0.0 configuration changelog tables, exact 3.5.16 → 4.0.11 BOM diff and major Spring portfolio migration notes; still verify exact-patch property metadata, exhaustive goal/task API changes, complete issue/security detail for the selected patch range and ecosystem compatibility matrices |
| 4.1 | releases-4x.md, transitions/4-0-to-4-1.md | PARTIAL | Complete release/patch notes, migration guidance, BOM/plugin/property coverage |
| 4.2 | releases-4x.md, transitions/4-1-to-4-2.md | PARTIAL | Complete release/patch notes, migration guidance, BOM/plugin/property coverage |

## What this status means

- **NOT-COVERED:** no sufficiently detailed local release-specific knowledge has been established for this line.
- **PARTIAL:** curated migration highlights exist, but they are not exhaustive against the official source set.
- **MIGRATION-READY:** may be assigned only after the required source set and topic checklist in documentation-coverage.md are completed and reviewed.

At this snapshot, no full feature line is being declared MIGRATION-READY by this status file. This is intentional: the update improves the reference architecture and adds detailed domain procedures, but does not claim that every historical official release note and patch note has been transcribed or checked.

## Completion workflow

For each release line:
1. Obtain the official source material through a maintainer-controlled research/update process.
2. Fill a version-specific document using release-reference-template.md.
3. Record each relevant change using the schema in documentation-coverage.md.
4. Compare the exact Boot BOM, system requirements and Maven/Gradle plugin docs.
5. Add exact patch notes for the relevant version range.
6. Validate examples where possible and label them accurately.
7. Have a second technical review for version accuracy and missing topics.
8. Update this status from NOT-COVERED/PARTIAL to MIGRATION-READY only when evidence supports it.

## Migration-agent rule

If the user's source-to-target route includes a NOT-COVERED line, do not perform migration edits that depend on that line's undocumented behavior. If the route includes a PARTIAL line, inspect the actual project and block only the affected migration decisions that rely on missing evidence; do not claim the route is fully evidenced. Explain the limitation and the exact missing documentation needed.


## Phase 1 progress — 3.5 → 4.0 (2026-12-29)

- Added `transitions/3-5-to-4-0-detailed-inventory.md`, based on the official Spring Boot 4.0 Migration Guide reviewed on 2026-12-29.
- Captured the guide's major removal, modularization/starter, core, build, Jackson, Actuator, web, data, messaging, Batch and testing topics in original wording.
- Captured the official main/test starter mapping table and explicit property changes named by the guide.
- Updated the skill's required reading list to include the detailed inventory.
- **4.0 remains PARTIAL.** The selected 3.5.16 → 4.0.11 BOM diff and 3.5.8 → 4.0.0 configuration changelog are now captured. Still outstanding are exact-patch configuration metadata comparisons, exhaustive Maven/Gradle plugin API changes, every relevant 4.0 patch note and full portfolio compatibility matrices. No implementation examples are marked tested.

- Added a source-parsed Maven BOM comparison for Boot 3.5.16 → 4.0.11. This improves dependency evidence for those exact patch versions only; other source/target patches require regenerated diffs. The 4.0 line remains PARTIAL.
- Added the official Boot 4.0 configuration changelog snapshot (3.5.8 → 4.0.0): 10 deprecated, 125 added and 179 removed property entries. These counts describe changelog table rows, not application-level properties affected. Exact patch-level metadata remains to be checked.
- Added Boot 4.0 release-note summary and versioned Maven/Gradle plugin baseline comparison. Detailed plugin goal/task API diffs remain outstanding; Boot 4.0 remains PARTIAL.
- Added official 3.5.0 configuration changelog snapshot (3.4.6 → 3.5.0): 25 deprecated, 64 added and 9 removed property entries. These counts describe changelog table rows, not application-level properties affected. The 3.5 line remains PARTIAL.
- Added a concise Boot 4.0.0–4.0.11 patch-note index with migration-sensitive themes and direct links. It is not a full issue-by-issue or security-advisory mirror; exact release notes remain required for relevant application areas.
- Added a 3.5.0–3.5.16 patch release index with dates and migration-sensitive themes. It is a summary, not a full issue-by-issue or CVE mirror; exact release notes remain linked.
- Added a versioned Maven/Gradle plugin comparison: Maven `includeOptional` default changes true → false; Maven embedded launch-script/executable/classic-loader parameters and Gradle `launchScript` support are removed; AOT and wrapper/plugin requirements are documented. The comparison covers selected reference sections, not every plugin API.
- Added Boot 4.0.11 managed-version table and major migration checks for Framework 7, Security 7, Data 2025.1, Batch 6, AMQP 4, Kafka 4, Integration 7 and Spring Cloud 2025.1 compatibility. This is curated coverage; full per-project API inventories and third-party compatibility matrices remain outstanding.
- Added a direct versioned application-properties appendix comparison for 3.5.16 → 4.0.10: 134 added keys, 134 removed keys and 17 changed displayed defaults. This is a documentation-level diff; exact application-classpath metadata and runtime binding remain to be checked.
- Expanded build-plugin verification: compared Maven run/build-image/build-info/goals/integration-test/AOT/packaging pages and Gradle packaging/OCI/running/AOT/dependency-management/plugin-reaction pages; checked public BootJar/BootWar/BootBuildImage API summaries. The removed Gradle `launchScript` API is now explicitly recorded.

| 4.1 | releases-4x.md, transitions/4-0-to-4-1.md, transitions/release-notes-4-1.md, transitions/patch-notes-4-1.md, transitions/config-property-diff-4-0-7-to-4-1-0.md, transitions/property-appendix-diff-4-0-10-to-4-1-3.md, transitions/bom-diff-4-0-11-to-4-1-4.md, transitions/build-plugin-diff-4-0-to-4-1.md, transitions/spring-grpc-1-0-to-1-1.md, transitions/ecosystem-compatibility-4-0-to-4-1.md | PARTIAL | Added official 4.1.0 release/configuration notes, 4.1.0–4.1.4 patch index, exact 4.0.11 → 4.1.4 BOM diff, 4.0.10 → 4.1.3 property appendix diff and gRPC 1.1 migration notes; full portfolio compatibility, complete patch issue/security review and build/test validation remain |- Added 4.1 build-plugin migration notes for Maven classpath-based layers, Maven AOT skip behavior, Gradle BuildImage environment flags, BuildInfo output path and the 4.1.1 Protobuf/gRPC opt-in change.
- Added 4.1.4 exact Spring portfolio version alignment and migration notes for Spring Data 2026.0, Security 7.1, Kafka 4.1, AMQP 4.1, Integration 7.1, gRPC 1.1 and Cloud compatibility. Full project-specific API inventories remain outstanding.

| 4.2 | releases-4x.md, transitions/4-1-to-4-2.md, transitions/release-notes-4-2.md, transitions/patch-notes-4-2.md, transitions/config-property-diff-4-1-3-to-4-2-0.md, transitions/property-appendix-diff-4-1-3-to-4-2-0.md, transitions/bom-diff-4-1-4-to-4-2-1.md, transitions/build-plugin-diff-4-1-to-4-2.md, transitions/ecosystem-compatibility-4-1-to-4-2.md | PARTIAL | Added Boot 4.2.0 release/configuration notes, 4.2.1 patch notes, exact 4.1.4 → 4.2.1 BOM diff, property appendix diff and build-plugin/ecosystem checks; Spring Cloud 4.2 compatibility is not listed in the current official matrix and must be verified before migration; full portfolio API and build validation remain |