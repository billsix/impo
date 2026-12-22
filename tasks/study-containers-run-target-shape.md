# Do the study containers follow the template's run-target shape?

**Completed:** 2026-12-22 (William Emerison Six <billsix@gmail.com>, go-ahead in an away
batch; work by the agent)

**Source:** github.com/billsix/runClaudeInContainer
`tasks/review/2026/12/21/fleet-template-conformance.md`, finding 9 and "Deliberate
variations" (impo `study`).

## Outcome

The fleet check of 2026-12-21 found the template's run-target shape (`CONTAINER_CMD`
detection, a `REPO_MOUNT` variable, `shell-exec`, `REQUIRE_IMAGE`, `shell.sh` ending in
`exec bash "$@"`) mostly absent from `study` and `study/quiz`, with nothing recording
whether that was deliberate. The maintainer chose the agent's recommendation: adopt
`shell-exec` and `REQUIRE_IMAGE`, and record the rest as deliberate. The record is the
"Run targets" bullet in `study/CLAUDE.md`.

## What each container took, and what is recorded as deliberate

| Container | Before | Changed | Recorded as deliberate |
| -- | -- | -- | -- |
| `study` | `CONTAINER_CMD` detection already; `shell` with its own flags; no `shell-exec` | `SHELL_RUN_FLAGS` shared by `shell` and a new `shell-exec` (cwd `/impo/study`), `REQUIRE_IMAGE` | `FROM ${BASE}` (the tooling image holds the Fedora 45 base and dnf cache mounts); whole checkout at `/impo` with no `REPO_MOUNT` variable; no `entrypoint/shell.sh` |
| `study/quiz` | `CONTAINER_CMD` detection already; no `shell`, no `shell-exec` | new `shell` and `shell-exec` sharing `SHELL_RUN_FLAGS` (cwd `/impo/study/quiz`), `REQUIRE_IMAGE` | only `study/` mounted (at `/impo/study`), no `REPO_MOUNT`; no `entrypoint/shell.sh` |

`shell-exec` has no prerequisites in either; the other targets (`test`, `bank`,
`update-pins` and the rest) keep their `image` prerequisites, which this task did not
change. The `PODMAN_RUN_FLAGS` lines were left as they were, so the
`cgroups-probe-2026-12-22` branch merges cleanly (checked with `git merge-tree`).

## Verification (2026-12-22, nested podman in the sandbox)

- `make -n shell-exec CMD=true` printed the `image exists` test and the expected `run`
  line (no `-it`, the shared flags, the right mount and cwd) in both.
- `make shell-exec` with neither `CMD` nor `SCRIPT` printed the usage error and exited 2
  in both.
- Neither image (`impo-study`, `impo-quiz`) was built, so `make shell-exec CMD=true`
  printed "no '<image>' image: run 'make image' first" and exited 2 in both. A real
  `shell-exec` run was not possible without building them, and no image was built for
  this task.
- `make help` lists `shell` and `shell-exec` in both.
- Markdown: the pinned mdformat over `study/CLAUDE.md` (not the whole-repo
  `make format-markdown`).
