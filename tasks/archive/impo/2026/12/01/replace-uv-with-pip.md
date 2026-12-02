# Install the study notebook image's Python packages with pip, not uv

**Archived:** 2026-12-01

**Part of:** github.com/billsix/runClaudeInContainer `tasks/archive/2026/12/01/replace-uv-with-pip-in-python-image-advice.md` (the decision and the new rule)

The problem-notebook image (`study/notebooks/Dockerfile`) was impo's only uv user. It no longer
installs uv: `/venv` is `python3 -m venv`, filled with
`pip install --force-reinstall -c /opt/notebooks/constraints.txt -r requirements.in` (the cache
mount is `/root/.cache/pip`; `UV_LINK_MODE` became `PIP_DISABLE_PIP_VERSION_CHECK=1`), and
`study/notebooks/entrypoint/install-epix.sh` installs nanobind and the ePiX front-end with pip.

`make -C study update-pins` used to run `uv pip compile --python-version 3.15` on the host. pip
can only resolve for the interpreter it runs on, so the recipe now runs in the notebook image
(`NB_RUN`, prerequisite `notebook-image`): it installs `requirements.in` into a clean venv made with
`/usr/bin/python3` (the image puts `/venv/bin` first on `PATH`) and writes its `pip freeze --all`,
minus pip. `study/CLAUDE.md` and `requirements.in` say pip. `constraints.txt` is unchanged.
`tasks/pin-ty-in-openstax-tooling-image.md` was reworded for pip on the same branch.

**Checked 2026-12-01 (nested):** `make -C study notebook-image` built.
`make -C study problem-notebooks SECTIONS=1.1` generated and executed `1.1.ipynb` (PASS). The
command still exited 1, for a reason that predates this change: a `SECTIONS` run deletes every
`*.status.json`, but executes only the named sections, while `output/notebooks/prealgebra-2e/`
still holds the other sections' `.py` files from an earlier full run, so `notebooks.py summary`
lists them as not executed.
