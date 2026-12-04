# Bind-mount build-only install scripts into their RUN instead of COPYing them

**Created:** 2026-11-26 (William Emerison Six <billsix@gmail.com>). **Done:**
2026-12-04, overnight batch, branch `overnight-2026-12-04`.

**Source:** github.com/billsix/runClaudeInContainer
`tasks/reference/build-time-bind-mounts-for-install-scripts.md` (the rule and its
measurements)

## What was done

A build-only script (or input file) that a `COPY` put in the image is now a
`RUN --mount=type=bind` on the `RUN` that uses it, so the image no longer keeps it and
the layer's cache keys on the file. Converted with
github.com/billsix/runClaudeInContainer `tools/convert_install_copy_to_bind_mount.py`
where its forms fit, by hand otherwise, then read line by line.

- **Converted:** `study/notebooks/entrypoint/install-epix-deps.sh` and
  `install-epix.sh`, each mounted into the `RUN` that runs it.
- **Kept as `COPY`:** in `study/notebooks/Dockerfile`, `requirements.in` and
  `constraints.txt` (two `RUN`s read them from `/opt/notebooks/`, and `install-epix.sh`
  is handed the constraints path); in `openstax/tooling/Dockerfile`, every listed script
  (`shell.sh`, `pdf.sh`, `convert.sh`, `html.sh`, `epub.sh`, `format.sh`,
  `check-tools.sh`), which the book Makefiles and the CI gate run in the container.

## Check

`make -C study notebook-image` built; one problem notebook executed on it
(`problem-notebooks SECTIONS=1.1`: `PASS`), and `import epix` works in the image.
