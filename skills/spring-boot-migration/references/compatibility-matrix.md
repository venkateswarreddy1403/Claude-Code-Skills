# Compatibility Matrix

**Verified for Spring Boot 4.2.0 on 2026-12-29.** Always check the exact patch's official system requirements before execution; this matrix is a snapshot, not a live service.

## Spring Boot 4.2.0 baseline

| Component | Verified requirement |
|---|---|
| Java | 17 or later; official page lists compatibility through Java 27 |
| Spring Framework | 7.1.0 or later |
| Maven | 3.6.3 or later |
| Gradle | 8.14+ within 8.x, or 9.x |
| Servlet baseline | Servlet 6.1+ |
| Embedded Tomcat | 11.0.x |
| Embedded Jetty | 12.1.x |
| GraalVM native image | GraalVM 25 or later |
| Native Build Tools | 1.1.18 or later per system requirements snapshot |

## Cross-version platform landmarks

| Spring Boot line | Java baseline | Spring Framework generation | Jakarta/Servlet context |
|---|---:|---|---|
| 2.x | Depends on exact 2.x feature line; older lines support older JDKs | 5.x | Java EE-era APIs; inspect exact line |
| 3.0+ | 17+ | 6.0+ | Jakarta EE 10 generation; Servlet 6.0 |
| 4.0+ | 17+ | 7.0+ | Jakarta EE 11; Servlet 6.1 |
| 4.2.0 | 17+ | 7.1+ | Servlet 6.1+ |

Do not use this abbreviated table to validate a specific older 2.x/3.x patch. Consult its archived system requirements and dependency management.

## Build tool checks

### Maven
- Read Maven Wrapper properties and actual Maven runtime: ./mvnw -v (Windows: mvnw.cmd -v).
- Verify Maven version meets target requirements.
- Verify Maven Compiler Plugin, Surefire, Failsafe, Enforcer, JaCoCo, Checkstyle/SpotBugs and Spring Boot Maven Plugin versions.
- Check whether the project uses Spring Boot parent or imports spring-boot-dependencies BOM.
- Verify plugin management and dependency management separately.

### Gradle
- Read Gradle Wrapper distribution URL and actual runtime: ./gradlew -v (Windows: gradlew.bat -v).
- Verify Spring Boot Gradle plugin compatibility.
- Inspect Java toolchains, Kotlin plugin, dependency constraints, platforms/BOMs, convention plugins and version catalogs.
- Review task configuration and plugin compatibility with target Gradle.

## Compatibility rules

1. Spring Boot's dependency management is a tested set. Prefer its managed versions unless a documented reason requires an override.
2. Spring Cloud and other Spring portfolio projects have independent release trains. Verify their official compatibility matrix; never infer compatibility solely from Boot version.
3. Third-party libraries that integrate with Spring must explicitly support the target Spring Framework/Boot generation.
4. Jakarta namespace compatibility is not solved by changing imports alone. Update APIs, dependencies, transitive dependencies, generated sources, XML descriptors and container APIs together.
5. Servlet container compatibility matters for both embedded and externally deployed WAR applications.
6. JDK used by Maven/Gradle, compiler bytecode target, CI JDK and production runtime must be checked independently.
7. Native image, Kotlin, Groovy and annotation processor requirements need their own compatibility checks.

## Official source

https://docs.spring.io/spring-boot/system-requirements.html


## Per-release compatibility capture requirements

The table at the top of this file is a snapshot for Boot 4.2.0 and must not be generalized to earlier or later releases. For every supported feature line, maintain a separate row or linked version sheet with:
- Java minimum and documented compatible range.
- Required Spring Framework version.
- Maven minimum and Gradle minimum/range.
- Embedded servlet container versions and servlet API level.
- Kotlin/Groovy versions where documented.
- GraalVM/native-image and Native Build Tools requirements.
- Maven/Gradle plugin compatibility.
- Exact official source URL, section and checked date.

Do not fill older release rows by extrapolating from the current system requirements page.

## Project-level compatibility matrix

For each actual dependency, record:

| Component/artifact | Current version | Target managed version | Official compatibility evidence | Project build/test result | Outcome |
|---|---|---|---|---|---|

Keep official support and observed build success as separate columns. A successful resolution/build does not establish vendor support.

## Selected route: Boot 3.5.16 → 4.2.1

Use [the exact route-specific system-requirements matrix](transitions/system-requirements-3-5-to-4-2.md) for Java, Maven, Gradle, GraalVM and Native Build Tools requirements across 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1. Do not apply the Boot 4.2.0 snapshot above to the older route stages.
