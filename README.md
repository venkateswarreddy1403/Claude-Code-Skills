# Claude Code Skills & Developer Agents

A practical collection of reusable AI coding **Skills**, **Agents**, and **MCP server configurations** for backend and frontend engineering.

The collection is weighted toward Java 17, Spring Boot, BFF development, microservices, REST APIs, Angular, TypeScript, and Playwright testing. Skills use the open Agent Skills-style `SKILL.md` folder format; agent files in `agents/` are Claude Code subagent definitions.

## Repository structure

```text
skills/
  code-reviewer/
  java-spring-boot/
  bff-microservices/
  spring-boot-testing/
  angular-typescript/
  playwright-e2e/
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
| [BFF / Microservices Engineering](skills/bff-microservices/SKILL.md) | Frontend-specific APIs, downstream service integration, Feign/WebClient, resilience and contracts |
| [Spring Boot Testing](skills/spring-boot-testing/SKILL.md) | JUnit, Mockito, MVC tests, integration tests, downstream HTTP tests |
| [Angular / TypeScript Engineering](skills/angular-typescript/SKILL.md) | Angular features, RxJS, API integration, Material MDC migration |
| [Playwright E2E Testing](skills/playwright-e2e/SKILL.md) | TypeScript E2E, Cucumber BDD, multi-tab flows, stable assertions |
| [Code Reviewer](skills/code-reviewer/SKILL.md) | Diff-first review with verified, severity-ranked findings |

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

- **Claude Code:** copy a skill folder into `.claude/skills/` in a project or `~/.claude/skills/` for your user profile. Keep the folder name and `SKILL.md` together.
- **Other Agent Skills-compatible tools:** use the same `SKILL.md` folders where the client supports the Agent Skills format. Client-specific discovery paths may differ.
- Read each skill before enabling it. Skills guide behavior; they do not install dependencies or execute themselves.

## Using the agents

The Markdown files in `agents/` are Claude Code subagent definitions. Copy selected files into `.claude/agents/` for project scope or `~/.claude/agents/` for user scope. Other coding agents may require adapting the frontmatter and tool permissions.

## Curation principles

- Inspect the repository's existing patterns and versions before suggesting code.
- Prefer official, version-specific documentation over assumptions.
- Avoid unnecessary dependencies, framework upgrades, and architecture changes.
- Never claim tests, scans, or deployments were run unless they actually were.
- Keep secrets out of source and logs; ask before destructive or external actions.

## Sources and licensing

Some files are copied or adapted from the aitmpl / Claude Code Templates catalog. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for exact source paths and license information. The other skills and agents are original curated material for this repository.
