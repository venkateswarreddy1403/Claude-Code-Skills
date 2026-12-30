# Offline change cards

These cards override model memory. Apply a card only when its Detect step matches.
They cover selected changes only. Compile and test after each card.

## Security 7: DSL (Boot 3.5 -> 4.0)
Detect: `authorizeRequests`, `.and()` in an HttpSecurity chain.

Before:
```java
http.authorizeRequests()
    .requestMatchers("/public/**").permitAll()
    .anyRequest().authenticated()
    .and().formLogin();
```
After:
```java
http.authorizeHttpRequests(auth -> auth
        .requestMatchers("/public/**").permitAll()
        .anyRequest().authenticated())
    .formLogin(Customizer.withDefaults());
```
Verify: tests for anonymous, allowed and forbidden users on each rule.

## Security 7: request matchers
Detect: `AntPathRequestMatcher`, `MvcRequestMatcher`.
Before: `new AntPathRequestMatcher("/api/**")`
After: `PathPatternRequestMatcher.withDefaults().matcher("/api/**")`
(package `org.springframework.security.web.servlet.util.matcher`).
Verify: patterns are absolute paths without the context path; test every matched route.

## Security 7: other removals
- `AuthorizationManager#check` -> `authorize`.
- `AccessDecisionManager` / `AccessDecisionVoter`: add `org.springframework.security:spring-security-access`, or move to `AuthorizationManager`.
- OAuth2 password grant: removed. Stop and ask the user for a replacement flow.
- Apache DS embedded LDAP: removed, use UnboundID. OpenSAML 4: removed, use OpenSAML 5.

## Jackson 3 (Boot 4.0)
Detect: `com.fasterxml.jackson.databind`, `ObjectMapper`, `@JsonComponent`, `@JsonMixin`, `spring.jackson.read.`, `spring.jackson.write.`, `spring.jackson.parser.`
- Packages `com.fasterxml.jackson` -> `tools.jackson`. Exception: annotations stay in `com.fasterxml.jackson.annotation`.
- Mapper beans: define `JsonMapper` (`JsonMapper.builder().build()`), not only `ObjectMapper`.
- `@JsonComponent` -> `@JacksonComponent`; `@JsonMixin` -> `@JacksonMixin`.
- `spring.jackson.read.*` -> `spring.jackson.json.read.*`; `spring.jackson.write.*` -> `spring.jackson.json.write.*`.
- `spring.jackson.parser.*`: use `spring.jackson.json.read.*` where an equivalent exists, else `JsonMapperBuilderCustomizer`.
- All classpath modules are now registered. `spring.jackson.find-and-add-modules=false` turns this off.
Verify: compare JSON output of the main endpoints and messages before and after.

## Test mocks (Boot 4.0)
Detect: `@MockBean`, `@SpyBean`.
After: `@MockitoBean`, `@MockitoSpyBean` (`org.springframework.test.context.bean.override.mockito`).
These do not work inside `@Configuration` classes; move shared mocks to the test class.

## Forwarded headers and Tomcat (Boot 4.2)
Detect: `server.forward-headers-strategy`, `server.tomcat.use-relative-redirects`.
- -> `server.request.header.forwarded.strategy` (`native` becomes `web-server`). Never set both names.
- Tomcat rejects `naming=rfc-7239` and `use-prefix`; Jetty rejects `use-prefix`. Use strategy `framework` then.
- Relative redirects are now the default for **every application running on Tomcat**, including applications that do not define a matching Tomcat property. The effective default is `server.tomcat.servlet.use-relative-redirects=true`.
- Set `server.tomcat.servlet.use-relative-redirects=false` only when clients depend on the previous absolute-redirect behavior.
Verify: test redirect `Location` headers for applications running on Tomcat, including those with no explicit relative-redirect property; test client compatibility before opting out.
