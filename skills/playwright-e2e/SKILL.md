---
name: playwright-e2e-testing
description: Use when writing, debugging, or reviewing Playwright end-to-end tests in TypeScript, including stable locators, browser contexts, multi-tab flows, authentication, Cucumber BDD integration, and CI execution.
---

# Playwright E2E Testing

## Inspect the test framework
- Read Playwright config, package scripts, fixtures, page objects, Cucumber setup, tags, environment configuration, and existing test conventions.
- Reuse the project's browser/context fixtures and authentication state; do not create a parallel framework.
- Never place credentials or session tokens in test source, screenshots, logs, or committed storage-state files.

## Reliable tests
- Prefer role, label, placeholder, and test-id locators. Use CSS/XPath only when semantic locators are not viable.
- Avoid fixed sleeps. Use Playwright's auto-waiting and explicit assertions with meaningful timeouts.
- Assert user-visible outcomes rather than implementation details.
- Isolate test data and make cleanup explicit. Avoid order-dependent tests.
- Use web-first assertions such as `toBeVisible`, `toHaveText`, and `toHaveURL`.
- For absence checks, assert the element is not visible or does not exist using the correct locator semantics; ensure the page has reached a stable state before asserting absence.

## Multi-page and multi-tab flows
- Use `context.waitForEvent('page')` or the relevant page event before triggering an action that opens a new tab.
- Wait for the new page to reach the required state, then assert its URL and key content.
- Keep references to the correct page; do not accidentally continue assertions against the original tab.
- Close pages/contexts through fixtures or explicit cleanup.

## Cucumber BDD
- Keep feature files focused on business behavior, not UI implementation.
- Reuse step definitions and avoid duplicate ambiguous steps.
- Keep scenario state isolated. Do not store mutable cross-scenario state in module globals.
- Use tags consistently for smoke, regression, and environment-specific suites.
- Make step definitions thin; put reusable browser actions in page objects or task helpers.

## Debugging and CI
- On failure, inspect trace, screenshot, video, browser console, and network logs where available.
- Distinguish product defects from environment, test-data, and timing failures.
- Keep retries limited; retries must not hide flaky tests.
- Run the narrow test first, then the relevant suite. Report browser, environment, command, and outcome.
- Do not access production systems or perform destructive actions without explicit authorization.
