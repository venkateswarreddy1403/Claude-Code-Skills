# Claude Code Skills & Developer Agents

A practical collection of reusable AI coding **Skills**, **Agents**, and **MCP server configurations** for backend and frontend engineering.

The collection is weighted toward Java 17, Spring Boot, BFF development, microservices, REST APIs, Angular, TypeScript, and Playwright testing. It also includes broader design, architecture, backend, frontend, code-review, and skill-authoring toolkits sourced from aitmpl.

## Repository structure

```text
skills/
  code-reviewer/
  java-spring-boot/
  spring-boot-testing/
  spring-boot-migration/
  bff-microservices/
  angular-typescript/
  playwright-e2e/
  creative-design/
    frontend-design/
  development/
    code-reviewer/
    senior-backend/
    senior-architect/
    senior-frontend/
    skill-creator/
agents/
  backend-architect.md
  spring-boot-developer.md
  bff-microservices-architect.md
  java-code-reviewer.md
  security-reviewer.md
  playwright-qa-engineer.md
  angular-frontend-engineer.md
mcp/
  README.md
  portable/
  claude-code/
THIRD_PARTY_NOTICES.md
```

## Skills

| Skill | Best used for |
|---|---|
| [Java / Spring Boot Engineering](skills/java-spring-boot/SKILL.md) | Java backend implementation, REST APIs, validation, persistence, configuration, compatibility |
| [Spring Boot Migration](skills/spring-boot-migration/SKILL.md) | Version-agnostic Spring Boot migrations between user-selected releases, dynamic route planning, Maven parent-first and sequential module gates, compatibility and deprecation review |
| [Spring Boot Testing](skills/spring-boot-testing/SKILL.md) | JUnit, Mockito, MVC tests, integration tests, downstream HTTP tests |
| [BFF / Microservices Engineering](skills/bff-microservices/SKILL.md) | Frontend-specific APIs, downstream service integration, Feign/WebClient, resilience and contracts |
| [Angular / TypeScript Engineering](skills/angular-typescript/SKILL.md) | Angular features, RxJS, API integration, Material MDC migration |
| [Playwright E2E Testing](skills/playwright-e2e/SKILL.md) | TypeScript E2E, Cucumber BDD, multi-tab flows, stable assertions |
| [Code Reviewer](skills/development/code-reviewer/SKILL.md) | Diff-first review with verified, severity-ranked findings |
| [Frontend Design](skills/creative-design/frontend-design/SKILL.md) | Distinctive UI direction, typography, layout, visual design critique |
| [Senior Backend](skills/development/senior-backend/SKILL.md) | Backend API patterns, database optimization, security and helper scripts |
| [Senior Architect](skills/development/senior-architect/SKILL.md) | System design, architecture patterns, trade-off analysis and diagrams |
| [Senior Frontend](skills/development/senior-frontend/SKILL.md) | UI implementation, accessibility, responsive states and real-browser verification |
| [Skill Creator](skills/development/skill-creator/SKILL.md) | Create, validate, evaluate and iteratively improve reusable skills |

### Stack compatibility notes

The six aitmpl skills are mirrored in the same category-based folder layout used by the upstream catalog, with their original SKILL.md files and bundled resources. Their original technology focus is not identical to this repository's primary stack:

- **Senior Backend** is oriented toward Node.js/Express, Go, Python, PostgreSQL, GraphQL and REST. For Java 17/Spring Boot implementation, use [Java / Spring Boot Engineering](skills/java-spring-boot/SKILL.md) as the primary guide and consult Senior Backend for general backend concepts.
- **Senior Architect** lists React/Next.js, Node.js, mobile frameworks, PostgreSQL, GraphQL, Go and Python. Use its system-design methods, but validate technology decisions against the actual Java/Spring/Angular stack.
- **Senior Frontend** is strongest for React and common web UI workflows. Its accessibility, responsive design and browser-verification guidance is useful more broadly; use [Angular / TypeScript Engineering](skills/angular-typescript/SKILL.md) for Angular-specific implementation and migration details.
- **Frontend Design** focuses on visual direction and design critique; it complements rather than replaces framework-specific implementation guidance.

The helper scripts included with upstream skills are provided as source files. Review their behavior and dependencies before running them; no scripts were executed as part of this repository update.

## Agents

| Agent | Responsibility |
|---|---|
| [Backend Architect](agents/backend-architect.md) | Microservice boundaries, API design, distributed systems and observability |
| [Spring Boot Developer](agents/spring-boot-developer.md) | Java/Spring implementation and tests |
| [BFF / Microservices Architect](agents/bff-microservices-architect.md) | Endpoint mapping, aggregation, resilience and API contracts |
| [Java Code Reviewer](agents/java-code-reviewer.md) | Java/Spring/API/SQL/TypeScript code review |
| [Security Reviewer](agents/security-reviewer.md) | Application and API security review |
| [Playwright QA Engineer](agents/playwright-qa-engineer.md) | Playwright and Cucumber automation |
| [Angular Frontend Engineer](agents/angular-frontend-engineer.md) | Angular development and migration |

## MCP servers

See [MCP setup and security notes](mcp/README.md). Context7 and Playwright are included as portable stdio server examples, plus a Claude Code configuration example. No API keys or tokens are included.

## Using the skills

- **Claude Code:** copy a skill folder into .claude/skills/ in a project or ~/.claude/skills/ for your user profile. Keep the folder name and SKILL.md together, including any bundled references/, scripts/, agents/, assets/ and eval-viewer/ directories.
- **Other Agent Skills-compatible tools:** use the same SKILL.md folders where the client supports the Agent Skills format. Client-specific discovery paths may differ.
- Read each skill before enabling it. Skills guide behavior; they do not install dependencies or execute themselves.

## Using the agents

The Markdown files in agents/ are Claude Code subagent definitions. Copy selected files into .claude/agents/ for project scope or ~/.claude/agents/ for user scope. Other coding agents may require adapting the frontmatter and tool permissions.

## Curation principles

- Inspect the repository's existing patterns and versions before suggesting code.
- Prefer official, version-specific documentation over assumptions.
- Avoid unnecessary dependencies, framework upgrades, and architecture changes.
- Never claim tests, scans, or deployments were run unless they actually were.
- Keep secrets out of source and logs; ask before destructive or external actions.

## Sources and licensing

Some files are copied or adapted from the aitmpl / Claude Code Templates catalog and upstream skill sources. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the skill-specific license/notice files for source paths and license information.
