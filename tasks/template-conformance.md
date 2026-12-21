# Container template conformance: a .dockerignore

**Status:** in progress (fleet check, William Emerison Six <billsix@gmail.com>,
2026-12-21: "go ahead with the fleet conformance check")

**Priority:** 6

**Difficulty:** 1

**Source:** github.com/billsix/runClaudeInContainer
`tasks/review/2026/12/21/fleet-template-conformance.md`, finding 5.

## BLUF

`openstax/tooling/Dockerfile` copies `tools/` with no `.dockerignore`, so its
`__pycache__` and the `.pytest_cache`/`.ruff_cache` next to it go to the builder. Done
means a `.dockerignore` that excludes them and none of the copied paths, and the image
builds.

## Open questions

None.
