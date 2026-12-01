# Pin `ty` (and the other Python gate tools) in the `openstax/tooling` image

**Status:** ready (go-ahead from William Emerison Six <billsix@gmail.com>, 2026-12-01)
**Priority:** 3
**Difficulty:** 3

## BLUF

`openstax/tooling/Dockerfile` installs `ty`, `ruff`, `pytest` and `lxml` from Fedora's dnf repos,
unpinned, so every fresh image build (CI's `checks.yml`, `make ci-local`) gets whatever Fedora
ships that day. `ty` has renamed a rule twice in two weeks, and each rename turned the gate red.
Move the Python packages into a `/venv`, installed with `uv pip` against a `uv pip compile`d
`constraints.txt`, with a `make update-pins` target to regenerate it. Done means `make ci-local`
passes with the pinned set and a newer Fedora `ty` cannot change the result.

## Context

- **The two renames:**
  - 2026-11-18, `unresolved-import` to `import-not-found`:
    `tasks/archive/impo/2026/11/18/upgrade-openstax-tooling-image-to-fedora-45.md`.
  - 2026-12-01, `import-not-found` to `missing-module-member` for `from lxml import etree`
    (Fedora `ty` 0.0.107). Found by the first `make ci-local` run, before CI saw it:
    `tasks/archive/impo/2026/12/01/add-ci-local-target.md`.
- **The image:** `openstax/tooling/Dockerfile`'s first `RUN` installs `python3`, `python3-lxml`,
  `python3-pytest`, `ruff` and `ty` with dnf. A late build step runs
  `entrypoint/check-tools.sh` (ruff check, the annotation checker, `ty check tools/`, pytest), so
  the gate runs at image-build time. `make type-check` in `openstax/tooling/Makefile` builds the
  lean image (`WITH_TEXLIVE=0`). The same Dockerfile builds every book (`WITH_TEXLIVE=1`), so a
  change here rebuilds every book image too.
- **The house rule** (github.com/billsix/runClaudeInContainer `CLAUDE.md`, "Python deps in a
  container image: the venv copy wins, and lock everything"): `uv pip install` every Python
  package into `/venv`, even ones Fedora also ships, pinned by a `uv pip compile`d
  `constraints.txt` covering direct and transitive dependencies, installed with `-c`, regenerated
  by `make update-pins`. Don't pin the dnf copies, and don't install with plain `pip`, or the
  `/venv/bin` scripts are missing.
- **Worked example:** github.com/billsix/geometricalgebra pins `ty==0.0.107` and `ruff==0.17.4` in
  its `constraints.txt`, with an `update-pins` target in its `Makefile`. Read both before starting.

## Plan

1. Add `openstax/tooling/requirements.in` (`lxml`, `pytest`, `ruff`, `ty`) and generate
   `constraints.txt` with `uv pip compile` in the container. Pin `ty` at 0.0.107, which the
   current suppressions match.
2. In the Dockerfile, keep `python3`, `make`, `pandoc` and the rest on dnf. Add `uv` and create
   `/venv`, install with `uv pip install -r requirements.in -c constraints.txt`, and put
   `/venv/bin` first on `PATH`, so `check-tools.sh` and `format.sh` find the pinned tools with no
   script change. Drop `python3-lxml`, `python3-pytest`, `ruff` and `ty` from dnf.
3. Add `make update-pins` to `openstax/tooling/Makefile` (container, network).
4. Check that the converter still runs under the venv's `lxml` in a book build: one
   `make <book>` with the full image, chosen for a short build.
5. Run `make ci-local` from the repo root and record the summary here. Note the pins and
   `update-pins` in `CLAUDE.md`.

## Open questions

None. The approach follows the house rule above.
