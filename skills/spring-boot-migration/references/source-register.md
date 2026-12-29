# Source Register and Provenance

**Checked on:** 2026-12-29  
**Primary source policy:** Prefer official Spring documentation, Spring project release notes and official GitHub repositories. Third-party summaries are not authoritative for migration decisions.

## Official Spring Boot references

| Topic | Source |
|---|---|
| Spring Boot system requirements | https://docs.spring.io/spring-boot/system-requirements.html |
| General upgrading instructions | https://docs.spring.io/spring-boot/upgrading.html |
| Older release notes index (1.x–3.5) | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-Older-Release-Notes |
| 3.0 migration guide | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide |
| 3.1 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.1-Release-Notes |
| 3.2 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.2-Release-Notes |
| 3.3 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.3-Release-Notes |
| 3.4 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.4-Release-Notes |
| 3.5 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.5-Release-Notes |
| 3.5 upgrading page | https://docs.spring.io/spring-boot/3.5/upgrading.html |
| 4.0 migration guide | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide |
| 4.0 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes |
| 4.1 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes |
| 4.2 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes |
| 4.2.0 announcement | https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now/ |
| Spring Boot releases | https://github.com/spring-projects/spring-boot/releases |

## Verified facts used in this snapshot

- Official Spring announcement states Spring Boot 4.2.0 GA was released on 2026-11-19.
- Official Spring Boot GitHub release listing showed 4.2.1 as the latest 4.2 patch on 2026-12-29.
- Official system requirements page states Boot 4.2.0 requires Java 17+, Spring Framework 7.1.0+, Maven 3.6.3+, and Gradle 8.14+ (8.x) or 9.x.
- Official Boot 3.0 migration guide recommends upgrading to latest 2.7.x before Boot 3.0.
- Official Boot 4.0 release notes recommend upgrading earlier 3.x applications to 3.5 before Boot 4.0.
- Official Boot 4.0 migration guide documents modularization, starter changes, Jackson 3, Jakarta EE 11/Servlet 6.1, Undertow removal and test support changes.
- Official Boot 4.1 release notes identify Boot 4.0 deprecation removals and 4.1-specific behavior/deprecation changes.
- Official Boot 4.2 release notes document removal of APIs deprecated in Boot 4.0 and new deprecations in 4.2.

## Source limitations

This repository contains locally authored migration summaries and official source links. It is not a complete verbatim offline mirror of every official Spring release note and every patch note. Therefore:
- The skill must not be described as containing every change in every 2.x/3.x/4.x patch.
- The 4.0, 4.1 and 4.2 transition summaries capture important migration-sensitive changes, but must be checked against the full local source snapshot during knowledge-base maintenance.
- The 3.1–3.5 minor-line reference captures selected migration-sensitive changes; it does not enumerate every property, dependency or API change.
- The 2.x feature-line document is primarily a route index; older 2.0–2.7 release-note details still need to be expanded into local snapshots for fully self-contained migration from every 2.x patch.
- If an application requires a change not described in the local references, the offline agent must stop and report a knowledge gap rather than relying on external links or model memory.
- Refresh this pack whenever a new release, patch, migration guide or compatibility requirement is published.

## Maintenance checklist

For each added source:
- Record title, canonical URL, version(s), publication/last-updated date and retrieval date.
- Preserve the relevant content locally or write a precise summary with provenance.
- Separate migration-breaking changes, deprecations, new features and bug fixes.
- Include before/after examples only when validated against the source.
- Record any source disagreement and resolve it using the most authoritative version-specific source.
