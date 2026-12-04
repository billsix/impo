# Python: wrapped calls stack one argument per line (trailing commas)

**Created:** 2026-12-04 (William Emerison Six <billsix@gmail.com>). **Done:**
2026-12-04, overnight batch, branch `overnight-2026-12-04`.

## What was done

The shared Python coding standard says a wrapped call, signature or display stacks its
items one per line, by a trailing comma after the last item
(github.com/billsix/runClaudeInContainer `tasks/reference/python-coding-standard.md`, "A
wrapped call stacks its arguments one per line"). The shared tool
`add_trailing_commas.py` (same repository, `tasks/reference/`) added the commas, and
`ruff format` stacked them.

- **Scope:** every tracked `.py` file of this repository's own:
  `openstax/tooling/tools/`, `study/`,
  `trench/elementary-differential-equations/tools/`, the root `tools/` and the
  `tasks/adhoc/` scripts, each under its nearest `pyproject.toml` (the root-level files
  under ruff's defaults), formatted with the pinned ruff 0.17.6 of the
  `openstax/tooling` image. Left out: `tools/ci_local.py` and
  `openstax/tooling/tools/check_local_annotations.py`, shared tools kept byte-identical
  to their canonical copies in runClaudeInContainer.
- **Baseline:** 10 file(s) had drifted from the pinned ruff; commit `012620d` formatted
  them first.
- **Commits:** 38 commas in 17 files, then `ruff format` (`13fe770`). A second run of
  the tool added nothing. The format commits are in `.git-blame-ignore-revs`.
- **Gates:** `openstax/tooling`'s `check-tools.sh` (ruff check, the annotation checker,
  ty, pytest 83) and `make -C study test` (ruff, ty, the annotation checker, 24 tests,
  every answer checked) passed. The gates run `ruff check`, not `ruff format --check`,
  which is how three gated files in `openstax/tooling/tools/` had drifted.
