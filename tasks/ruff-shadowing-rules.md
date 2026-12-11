# Turn on ruff's shadowing rules

**Created and completed:** 2026-12-11 (William Emerison Six <billsix@gmail.com> decided
the rule; the agent applied it in the overnight batch on branch `ruff-shadowing-rules`).
**Source:** github.com/billsix/runClaudeInContainer
`tasks/archive/2026/12/11/python-error-on-shadowed-names.md` (the rule, "Shadowing a
builtin is an error" in its `tasks/reference/python-coding-standard.md`, and the sweep
of every Python project of the maintainer's).

## What was done

The six rules (`A001`, `A002`, `A005`, `PLR1704`, `PLW2901`, `F402`) were added to the
three ruff configurations: `openstax/tooling/pyproject.toml`, `study/pyproject.toml` and
`trench/elementary-differential-equations/tools/pyproject.toml`. The two findings were
`PLW2901` in `openstax/tooling/tools/cnxml2tex/convert.py`'s table writer, which rebound
its loop variable `cells`; the loop now names the row `row_cells`, the padded row
`padded` and the header cells `headers`, with the same output.

## Verification

`ruff check` with the six rules was clean in all three directories (sandbox, ruff
0.17.6). The containerized gates, `make -C study format` and `make ci-local`
(`make type-check` and `make check-format-markdown`), ran after this commit at the end
of the batch; their result is in the batch report.
