# Module Gate Record Template

Copy this record for the parent POM and every module. Keep one record per version transition.

## Component
- Component name/path:
- Maven artifact or Gradle project:
- Component type: parent / aggregator / module / root build logic
- Module dependencies:
- Migration stage: source version → target version

## Analysis
- Current Boot/Java/build versions:
- Dependencies and overrides:
- Relevant transition references:
- Deprecated/removed APIs and properties:
- Compatibility risks:
- Baseline build/test status:

## Changes
- Files changed:
- Dependency changes:
- API/package changes:
- Configuration changes:
- Test changes:
- Reason/source for each material change:

## Review
- Review date/commit:
- Blocker findings:
- High findings:
- Medium/low findings:
- Fixes applied:
- Re-review result:

## Validation
- Build command and exit code:
- Unit test command/result:
- Integration test command/result:
- Dependency inspection:
- Deprecation scan and scope:
- Runtime/smoke/contract tests:
- Baseline failures distinguished:

## Stabilization decision
- Status: PASS / BLOCKED / PASS WITH EXCEPTION
- Remaining exceptions:
- Evidence:
- Reviewer notes:
- Next component allowed: YES only when PASS or explicitly approved exception
