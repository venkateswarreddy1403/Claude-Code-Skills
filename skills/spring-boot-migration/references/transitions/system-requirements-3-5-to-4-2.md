# System requirements: Spring Boot 3.5.16 → 4.2.1

**Checked:** 2026-12-29  
**Scope:** JVM and native-image build baselines for 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1.  
**Evidence:** SOURCE-VERIFIED against the versioned official Spring Boot system-requirements pages. This file summarizes published requirements; it does not certify a project's local JDK, wrapper, CI image or native toolchain.

## 1. Versioned requirements

| Requirement | Boot 3.5.16 | Boot 4.0.10 | Boot 4.1.3 | Boot 4.2 line (4.2.0 requirements page) |
|---|---|---|---|---|
| Java minimum | 17 | 17 | 17 | 17 |
| Java versions listed as compatible | up to 25 | up to 27 | up to 27 | up to 27 |
| Spring Framework minimum | 6.2.19 | 7.0.11 | 7.0.11 | 7.1.0 |
| Maven minimum | 3.6.3 | 3.6.3 | 3.6.3 | 3.6.3 |
| Gradle minimum | 7.x 7.6.4+ or 8.x 8.4+ | 8.x 8.14+ or 9.x | 8.x 8.14+ or 9.x | 8.x 8.14+ or 9.x |
| GraalVM Community / Native Image | 22.3+ | 25+ | 25+ | 25+ |
| GraalVM Native Build Tools | 0.10.6 | 0.11.5 | 1.1.18 | 1.1.18 |

**Target-patch qualification:** The published Boot 4.2 system-requirements page identifies 4.2.0. The selected migration target is Boot 4.2.1. The 4.2.1 patch release notes do not announce a changed Java, Maven, Gradle, GraalVM or Native Build Tools minimum; nevertheless, check the exact resolved build plugins and CI image rather than assuming an unpublished patch-specific baseline.

## 2. Migration implications

### JVM build

- Java 17 remains the minimum across the route. The maximum compatible Java listed by the versioned pages moves from Java 25 in Boot 3.5 to Java 27 in Boot 4.x.
- Maven remains at 3.6.3 or later for all selected lines.
- Gradle minimum moves from 7.6.4/8.4 to 8.14 for Gradle 8.x, with Gradle 9.x also supported. Update the wrapper and CI image together.
- Boot 4.0 and later require Servlet 6.1+ compatible containers for servlet deployments; verify container versions independently of the JVM baseline.

### Native image

- GraalVM Community baseline rises from 22.3 in Boot 3.5 to 25 in Boot 4.0 and remains 25 in Boot 4.1 and the Boot 4.2 line.
- Native Build Tools rises from 0.10.6 in Boot 3.5 to 0.11.5 in Boot 4.0, then to 1.1.18 in Boot 4.1; Boot 4.2 retains 1.1.18.
- Align Maven and Gradle Native Build Tools plugin versions with the Boot line. Do not keep an older native plugin simply because ordinary JVM compilation succeeds.
- Verify the actual GraalVM distribution, JDK, Native Image compiler, build plugin and CI runner architecture as one toolchain.
- Rebuild native images and run native integration tests after the upgrade. A successful JVM test suite does not validate native reachability metadata or AOT output.

## 3. Route checks

| Transition | GraalVM review unit | Native Build Tools review unit | Status |
|---|---|---|---|
| 3.5.16 → 4.0.11 | 22.3 → 25 | 0.10.6 → 0.11.5 | SOURCE-VERIFIED |
| 4.0.11 → 4.1.4 | 25 → 25 | 0.11.5 → 1.1.18 | SOURCE-VERIFIED |
| 4.1.4 → 4.2.1 | 25 → 25 | 1.1.18 → 1.1.18 | SOURCE-VERIFIED for the published 4.2.0 requirements page; no changed minimum identified in 4.2.1 patch notes |

## 4. Official sources

- Boot 3.5 system requirements: https://docs.spring.io/spring-boot/3.5/system-requirements.html
- Boot 4.0 system requirements: https://docs.spring.io/spring-boot/4.0/system-requirements.html
- Boot 4.1 system requirements: https://docs.spring.io/spring-boot/4.1/system-requirements.html
- Boot 4.2 system requirements: https://docs.spring.io/spring-boot/4.2/system-requirements.html
- Boot 4.0 Native Image guide: https://docs.spring.io/spring-boot/4.0/reference/packaging/native-image/introducing-graalvm-native-images.html
- Boot 4.1 Native Image guide: https://docs.spring.io/spring-boot/4.1/reference/packaging/native-image/introducing-graalvm-native-images.html
- Boot 4.2 Native Image guide: https://docs.spring.io/spring-boot/4.2/reference/packaging/native-image/introducing-graalvm-native-images.html

**Validation boundary:** No local application build, native-image compilation or native runtime test was executed as part of this source review.
