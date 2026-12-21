# Container template conformance: a .dockerignore

**Completed:** 2026-12-21, on branch `template-conformance-2026-12-21` (fleet check,
William Emerison Six <billsix@gmail.com>: "go ahead with the fleet conformance check").

**Source:** github.com/billsix/runClaudeInContainer
`tasks/review/2026/12/21/fleet-template-conformance.md`, finding 5.

## What was done

A `openstax/tooling/.dockerignore` keeps `__pycache__`, `.pytest_cache` and
`.ruff_cache` out of the build context. The `Dockerfile` copies `tools/` and named
files, none of them excluded.

## Verification

`make image` in `openstax/tooling` built with the `.dockerignore` in place; the image's
own test step passed (83 tests).
