# Do the wrapper containers follow the template's run-target shape?

**Status:** in progress (go-ahead: William Emerison Six <billsix@gmail.com>, 2026-12-22,
away batch)

**Priority:** 7

**Difficulty:** 4

**Source:** github.com/billsix/runClaudeInContainer
`tasks/review/2026/12/21/fleet-template-conformance.md`, finding 9 and "Deliberate
variations" (impo `study`).

## BLUF

The fleet check found the template's run-target shape (`CONTAINER_CMD` detection, a
`REPO_MOUNT` variable, `shell-exec`, `REQUIRE_IMAGE`, `shell.sh` ending in
`exec bash "$@"`) mostly absent from impo's `study` and `study/quiz` containers, and
nothing records whether that is deliberate. Done means either the shape is adopted
(where it fits) or `CLAUDE.md` records why not, so the next fleet check reads it as a
deliberate variation.

## Context

- Both build on the openstax tooling image (`ARG BASE`), so they have no Fedora `FROM`
  of their own; neither has `shell-exec`.
- Which containers lack what: the review record's table (rows `impo/study`,
  `impo/study/quiz`).

## Recommendation (agent, 2026-12-21)

Adopt `shell-exec` + `REQUIRE_IMAGE` (what lets an agent run the code without
rebuilding), and record in `CLAUDE.md` that the `FROM` is inherited from the tooling
image by design.

## Decisions (William Emerison Six <billsix@gmail.com>, 2026-12-22)

1. Yes: adopt `shell-exec` and `REQUIRE_IMAGE` in `study` and `study/quiz`, and record
   the rest as deliberate.
