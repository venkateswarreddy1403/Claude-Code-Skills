# Source Register and Provenance

**Checked on:** 2026-12-29  
**Primary source policy:** Prefer official Spring documentation, Spring project release notes and official GitHub repositories. Third-party summaries are not authoritative for migration decisions.

## Official Spring Boot references

| Topic | Source |
|---|---|
| Spring Boot system requirements | https://docs.spring.io/spring-boot/system-requirements.html |
| General upgrading instructions | https://docs.spring.io/spring-boot/upgrading.html |
| 3.5 upgrading page | https://docs.spring.io/spring-boot/3.5/upgrading.html |
| Spring Boot releases | https://github.com/spring-projects/spring-boot/releases |
| 3.0 migration guide | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide |
| 4.0 migration guide | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide |
| 4.0 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes |
| 4.2 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes |
| 4.2.0 announcement | https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now/ |

## Verified facts used in this snapshot

- Official Spring announcement states Spring Boot 4.2.0 GA was released on 2026-11-19.
- Official Spring Boot GitHub release listing showed 4.2.1 as the latest 4.2 patch on 2026-12-29.
- Official system requirements page states Boot 4.2.0 requires Java 17+, Spring Framework 7.1.0+, Maven 3.6.3+, and Gradle 8.14+ (8.x) or 9.x.
- Official Boot 3.0 migration guide recommends upgrading to latest 2.7.x before Boot 3.0.
- Official Boot 4.0 release notes recommend upgrading earlier 3.x applications to 3.5 before Boot 4.0.
- Official Boot 4.0 migration guide documents modularization, starter changes, Jackson 3, Jakarta EE 11/Servlet 6.1, Undertow removal and test support changes.
- Official Boot 4.2 release notes document removal of APIs deprecated in Boot 4.0 and new deprecations in 4.2.

## Source limitations

This repository contains migration summaries and navigation references. It does not yet embed the complete official release-note text for every 2.x, 3.x and 4.x patch. Therefore:
- The knowledge base must not be described as an exhaustive offline mirror of all Spring documentation.
- The 4.0 and 4.2 major transition summaries are more detailed than the 2.x and 3.x minor-line summaries.
- The 4.1 transition file is a deliberate completeness gate: its exact official guide/release-note content must be added before claiming the offline pack fully documents 4.0 → 4.1.
- Every 2.x/3.x intervening release note must be reviewed from a bundled snapshot or an expanded local summary before executing that exact path.
- Refresh this pack whenever a new release, patch, migration guide or compatibility requirement is published.

## Maintenance checklist

For each added source:
- Record title, canonical URL, version(s), publication/last-updated date and retrieval date.
- Preserve the relevant content locally or write a precise summary with provenance.
- Separate migration-breaking changes, deprecations, new features and bug fixes.
- Include before/after examples only when validated against the source.
- Record any source disagreement and resolve it using the most authoritative version-specific source.
