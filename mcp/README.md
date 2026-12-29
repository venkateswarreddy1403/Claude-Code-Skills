# MCP server configurations

This folder contains **client-neutral MCP server definitions** and a Claude Code example. MCP is a protocol: other clients can use the portable entries if they support the same transport and configuration format.

## Included servers

| Server | Purpose | Transport / setup | Notes |
|---|---|---|---|
| Context7 | Current, version-specific library documentation | Local stdio via `npx` | Context7 API key may be configured as an environment variable. |
| Playwright MCP | Browser automation, page inspection, screenshots and browser actions | Local stdio via `npx` | Browser access is powerful; review actions and use a test environment. |

## Files
- `portable/mcp-servers.json`: standard `mcpServers` entries intended to be adapted to any MCP-compatible client.
- `claude-code/.mcp.json.example`: Claude Code project-level example. Copy/merge the entries into the project's `.mcp.json`; do not overwrite an existing configuration.

## Setup
1. Install Node.js and npm/npx.
2. Copy the desired server entry into the MCP configuration used by your client.
3. Configure secrets through environment variables or a local untracked environment file. Never commit API keys.
4. Restart the client and approve only the tools you intend to use.
5. Verify the package name and current release before enabling a server; the package versions below reflect the aitmpl catalog snapshot used when this repository was curated.

## Security
- MCP tools may read files, operate a browser, or call external services. Review the server's source and permissions before enabling it.
- Use least-privilege credentials. Do not expose production browser sessions or secrets unnecessarily.
- Do not commit real tokens, passwords, cookies, or browser storage state.
- Pin versions for reproducibility, but periodically review and deliberately update them.
- These configurations are examples, not proof that a server is safe or compatible with every client.
