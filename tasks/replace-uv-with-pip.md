# Install the study notebook image's Python packages with pip, not uv

**Status:** in progress (go-ahead from William Emerison Six <billsix@gmail.com>, 2026-12-01)
**Priority:** 3
**Difficulty:** 2
**Part of:** github.com/billsix/runClaudeInContainer `tasks/replace-uv-with-pip-in-python-image-advice.md` (the decision and the new rule)

## BLUF

The problem-notebook image (`study/notebooks/Dockerfile`) is the only impo image that uses uv:
`uv venv`, `uv pip install -c constraints.txt`, and `uv pip compile` on the host for
`make -C study update-pins`. Switch to pip per runClaudeInContainer
`tasks/reference/python-coding-standard.md` ("Pin direct dependencies"). Done means no uv in
`study/`, the notebook image builds, and one section's notebooks still run.

## Context

- uv sites: `study/notebooks/Dockerfile` (`dnf install uv`, `UV_LINK_MODE`, `uv venv`, the install),
  `study/notebooks/entrypoint/install-epix.sh`, the `update-pins` recipe in `study/Makefile`, and
  the wording in `study/CLAUDE.md` and `study/notebooks/requirements.in`.
- `update-pins` ran `uv pip compile --python-version 3.15` on the host. pip can only resolve for the
  interpreter it runs on, so the recipe moves into the notebook image (`NB_RUN`), whose
  `/usr/bin/python3` is the image's Python.
- The `openstax/tooling` image installs its Python tools with dnf and does not use uv; pinning them
  is `tasks/pin-ty-in-openstax-tooling-image.md` on its own branch.
