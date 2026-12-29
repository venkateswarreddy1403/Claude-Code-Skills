# Scenario-Based Breakage Review

**Purpose:** Force the migration agent to test realistic failure scenarios that are not reliably detected by compilation or a happy-path unit-test suite. This guide is mandatory for application migrations and supplements, rather than replaces, the exact versioned migration references.

## Operating rule

For every scenario below, first decide whether it applies using repository evidence. If applicable, create or link a ledger obligation, capture source-version behavior where feasible, validate target behavior, and record the exact evidence. If applicability or behavior cannot be established, mark the item BLOCKED; do not silently skip it. Do not create production changes merely to satisfy a hypothetical scenario.

## Scenario matrix

| Scenario | How migration can break | Required discovery | Minimum validation / acceptance evidence |
|---|---|---|---|
| Multiple Boot declarations | Parent, child, imported BOM, plugin, Gradle convention plugin or version catalog selects conflicting Boot versions | Search all build files, profiles, included builds, plugin management and resolved graphs | Effective POM / Gradle dependency and plugin reports show one intentional aligned platform per application |
| Optional profiles | A profile-specific bean, route, property or dependency is missed because only the default profile is tested | Enumerate profile activation sources and deployment overlays without exposing secret values | Start and test every production-relevant profile combination; record combinations not reproducible as BLOCKED |
| Conditional or programmatic routes | Static annotation search misses routes registered through conditions, functional DSLs, custom HandlerMappings, servlet initializers or feature flags | Inspect route registration code, bean conditions, custom registrations and runtime route tables | Compare source and target runtime route inventories under representative profiles and flags |
| Inherited/composed endpoint annotations | Interface methods, meta-annotations, composed annotations or inherited controller methods are overlooked | Inspect type hierarchies, annotation composition and framework mapping registrations | Contract tests invoke each resolved route and verify method, path, media types and handler behavior |
| Gateway / ingress drift | Application endpoint remains present but gateway rewrite, prefix, host, service-discovery or ingress rule no longer reaches it | Reconcile app routes with Gateway, ingress, service mesh, API gateway and DNS/service definitions | Test external URL through the deployed routing layer, not only direct controller invocation |
| Management endpoint exposure | Actuator context path, separate port, exposure or security matcher changes expose sensitive endpoints or make probes fail | Inventory management port, base path, exposure include/exclude, network policy and security chain | Verify liveness/readiness/health and intended management endpoints from permitted and forbidden network/security contexts |
| Security matcher ordering | A broad matcher or changed filter-chain selection makes a protected route public or blocks a valid client | Inventory all SecurityFilterChain beans, order, request matchers, method security and authentication entry points | Positive and negative tests for anonymous, authenticated, wrong-role and correct-role callers on each critical route |
| Reverse proxy and forwarded headers | Redirects, absolute links, OAuth callbacks, secure cookies or client IP/rate limits use the wrong scheme, host, prefix or trust boundary | Inspect ingress/proxy topology, forwarded-header strategy, trusted proxy configuration and callback URLs | Run through a representative proxy; assert redirect URI, scheme/host/prefix, cookie flags and spoofed-header rejection |
| HTTP client migration | RestTemplate/RestClient/WebClient changes alter timeouts, pooling, TLS, proxy, interceptors, error mapping or observation | Inventory all client builders, custom request factories/connectors, interceptors and external destinations | Contract/integration tests cover success, 4xx/5xx, timeout, TLS, proxy, retry and connection lifecycle where used |
| Serialization and persisted payloads | Jackson/JAXB/JSON/XML/Avro/Protobuf changes break old stored records or messages while new round trips pass | Find custom serializers, type metadata, naming/null/date settings, schema registries and stored payload fixtures | Deserialize representative historical payloads and verify forward/backward compatibility against actual producer/consumer rollout order |
| Database rolling deployment | New schema or ORM mapping works after full deployment but old and new application instances cannot coexist during rollout or rollback | Inspect Flyway/Liquibase/scripts, DDL, indexes, constraints, entity mappings, database engine/version and rollout strategy | Prove expand-migrate-contract sequence where needed; test old/new app against transitional schema and document irreversible operations |
| Transaction and async boundaries | Framework or executor changes move work outside transactions, change rollback semantics or lose security/trace context | Inspect transactional calls, proxies/self-invocation, async/event listeners, executors and thread-local context use | Test commit/rollback, exception propagation, async completion, context propagation and duplicate/retry behavior |
| Messaging redelivery and ordering | Consumer behavior changes cause loss, duplicate processing, reordering, retry loops or DLQ routing changes | Inventory broker/client versions, ack mode, concurrency, retry, transaction, group/partition and DLQ settings | Broker-backed tests cover success, poison message, transient failure, redelivery, restart, ordering and idempotency |
| Batch restartability | Metadata schema/repository defaults change, so a job cannot restart or duplicates work after failure | Inspect job repository type, metadata tables/collections, job parameters, execution context and retention | Launch, fail, restart and verify intended records/side effects; validate production metadata compatibility |
| Bean graph and auto-configuration | Changed conditions, bean names, qualifiers, ordering or override behavior create missing/ambiguous beans or silently select another implementation | Capture key beans, condition evaluation report, custom auto-config imports and overrides | Context tests assert required bean types/qualifiers and behavior; inspect condition report on source and target |
| Reflection, scanning and AOT | Runtime-only classes disappear due to package moves, resource changes, reflection hints or generated metadata | Inspect reflection, ServiceLoader, component/entity/repository scans, META-INF resources and AOT/native hints | Run packaged artifact (not only IDE classpath); run AOT/native tests if those modes are deployed |
| Build succeeds but packaging differs | Executable JAR/WAR omits metadata/resources, layering or launch behavior changes | Inspect plugin configuration, archive contents, layers, launch scripts and deployment entrypoint | Inspect built artifact contents and launch it in the target runtime/container |
| Observability and probes | Metrics names/tags, tracing propagation, log fields or health groups change, breaking dashboards or rollout gates | Inventory dashboards, alerts, scrape config, tracing exporters, health groups and log parsers | Verify emitted telemetry and probe semantics against operational contracts; check sensitive-data redaction |
| Graceful shutdown and capacity | Thread pools, server connector, connection pools or shutdown behavior change, causing dropped in-flight work | Inspect server/executor/pool limits, termination grace period, orchestrator settings and queue drain behavior | Exercise termination under in-flight HTTP/message/batch work; verify drain, timeout and resource closure |
| Dependency vendor mismatch | BOM resolves a technically compilable but unsupported combination of Spring Cloud, driver, broker client or vendor SDK | Verify vendor compatibility for exact target patch, JDK, server and used modules | Record authoritative support evidence and run representative integration test; absent support evidence is BLOCKED |
| Rollback after partial deployment | Code rollback is impossible because schema, messages, caches or external side effects are no longer compatible | Inventory deployment strategy, schema changes, message format, cache keys and external side effects | Write and rehearse rollback/forward-fix procedure; prove compatibility for the actual rollback window |
| Test suite gives false confidence | Tests are skipped, excluded, run against mocks only, use stale fixtures or do not exercise production profiles | Inspect Surefire/Failsafe/Gradle test filters, tags, exclusions, test engines and CI workflow | Record executed test counts and exact commands; require integration/contract/runtime evidence for critical paths |

## Route inventory completeness traps

When building the endpoint register, explicitly check for:
- RequestMapping and composed mapping annotations on classes, interfaces and inherited methods.
- Functional MVC/WebFlux routers, nested router functions, custom HandlerMapping and programmatic servlet registrations.
- Conditional beans, profile-specific registrations, feature flags and routes loaded from remote configuration.
- Separate management server/port, custom Actuator endpoint extensions and custom base paths.
- Gateway predicates/filters, rewrites, service discovery, ingress annotations and service-mesh routing.
- WebSocket/STOMP handshakes and destinations, GraphQL operations, RSocket routes, gRPC services and streaming endpoints.
- Feign and declarative HTTP clients, generated clients, scheduled callers and cross-module consumers.
- Routes that exist in OpenAPI but not at runtime, and routes present at runtime but absent from published contracts.

Use runtime route enumeration only in a controlled environment. Do not expose sensitive Actuator mapping endpoints publicly or weaken security to make discovery convenient. If route enumeration is unavailable, combine static analysis and deployment configuration review, and keep any material uncertainty BLOCKED.

## Release and deployment sequence scenarios

For a rolling or blue/green deployment, validate compatibility across the coexistence window, not only after every instance runs the new version:
1. Old application + transitional database schema.
2. New application + transitional database schema.
3. Old and new application instances concurrently receiving traffic/messages, if the deployment model permits coexistence.
4. Old and new message producers/consumers during the compatibility window.
5. Rollback to the old application after the new version has written data or messages.
6. Forward recovery when rollback is unsafe.

If the actual deployment strategy is stop-the-world or maintenance-window based, record that evidence and test the actual sequence instead of assuming rolling deployment.

## Evidence and reporting rules

- Each applicable scenario must map to one or more stable ledger IDs.
- Record exact command, test name, profile, runtime topology, environment, result, and artifact/log location.
- Distinguish NOT-RUN, SKIPPED, BLOCKED, FAILED and PASS. Never convert unavailable evidence into PASS.
- A scenario is not validated solely because a unit test passes if the risk requires broker-, database-, proxy-, container- or production-like testing.
- Do not claim that all scenarios were tested when some were judged not applicable; report the applicability decision and evidence.
- Re-run affected scenarios after dependency, configuration, build, routing, security or schema changes.

## Final stop conditions

Block acceptance if any critical scenario is untested, any public/critical route is unaccounted for, any security boundary is ambiguous, any vendor compatibility required for production is unknown, any old/new coexistence or rollback constraint is unresolved, or any message/data contract can be broken by the deployment sequence.

A migration report may say **No known blockers within the tested scope** only after these checks and the main application-coverage acceptance gates pass. This is evidence-bounded wording, not a guarantee of zero defects.