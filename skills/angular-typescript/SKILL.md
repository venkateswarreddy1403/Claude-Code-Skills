---
name: angular-typescript-engineering
description: Use when developing or migrating Angular and TypeScript applications, including Angular Material MDC migrations, component/service design, RxJS, forms, routing, and frontend API integration.
---

# Angular and TypeScript Engineering

## Inspect before changing
- Read `package.json`, lockfile, Angular workspace configuration, TypeScript config, lint/test setup, and current Angular version.
- Follow the repository's standalone/NgModule conventions; do not mix patterns without a migration plan.
- Check the official Angular and Angular Material migration guidance for the exact source and target versions.
- Do not assume a schematic fully completes an MDC migration. Inspect template selectors, Sass/CSS, theming, density, typography, and visual regressions.

## Angular structure
- Keep components focused on presentation and user interaction; move reusable data access and business orchestration into services.
- Use typed inputs, outputs, forms, and API models. Avoid `any`; use `unknown` and narrow it when data is not yet trusted.
- Prefer reactive forms for complex validation and dynamic forms; use template-driven forms only where they fit existing project conventions.
- Use dependency injection consistently and keep service responsibilities narrow.
- Clean up subscriptions. Prefer the async pipe or lifecycle-aware RxJS interop supported by the installed Angular version.

## RxJS and async behavior
- Choose operators by semantics: `switchMap` for replaceable reads, `concatMap` for ordered writes, `mergeMap` for bounded concurrency, and `exhaustMap` to ignore duplicate triggers while work is active.
- Handle errors at the correct boundary. Avoid swallowing errors or returning success-shaped defaults that hide failures.
- Avoid nested subscriptions and unmanaged Subjects.
- Prevent stale responses from overwriting newer user selections.

## API integration
- Keep HTTP calls in services and type request/response contracts.
- Handle loading, empty, success, and error states explicitly.
- Avoid placing secrets in browser code. Never treat client-side route guards as backend authorization.
- Keep environment configuration free of credentials and private endpoints where possible.

## Angular Material / MDC migration
- Identify affected Material components and the installed Material version.
- Use official migration schematics where supported, then review all changed templates and styles.
- Replace legacy component selectors and Sass mixins only with the correct version-specific equivalents.
- Check typography, density, focus states, overlays, dialogs, menus, form fields, and responsive behavior.
- Compare key screens before and after; do not declare the migration complete based only on compilation.

## Tests and quality
- Follow the repository's test runner (Jest, Karma, or other) and mocking conventions.
- Test component behavior, service HTTP contracts, validation, loading/error states, and accessibility-relevant interactions.
- Avoid brittle tests coupled to private component fields or exact DOM structure.
- Run type checking, lint, unit tests, and production build as available.
- Report migration warnings and any visual/manual checks that remain.
