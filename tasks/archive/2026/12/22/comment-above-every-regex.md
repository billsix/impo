# A comment above every regular expression

**Completed:** 2026-12-22, on branch `regex-comments-2026-12-22` (William Emerison Six
<billsix@gmail.com>, 2026-12-22: approved the fan-out,
`tasks/archive/2026/12/22/comment-above-every-regex-fan-out.md` in
github.com/billsix/runClaudeInContainer).

## What was done

Every regular expression in this repository's own code got a plain-words comment above
it, per "A regular expression gets a comment above it" in
github.com/billsix/runClaudeInContainer `tasks/reference/code-style-conventions.md`.
`tasks/adhoc/comment-above-every-regex/discover.sh` (the fan-out's discovery script,
plus `--extended-regexp` and the C, JavaScript and Emacs Lisp idioms) listed 174 sites
in `data/regex-sites.txt`; 54 comments were added. The script and its list were removed
when this task was archived; they are in the work commit.

- Commented: the converter and its helpers in `openstax/tooling/tools/` (`cnxml2tex/`
  and `pandoc/preprocess.py`), the study tools (`study/tools/`), the Trench book's
  `tools/`, `tools/sync-pin-docs.py` and `tools/survey-upstream-books.py`, two
  `tasks/adhoc/` scripts, and the `help` target of each own `Makefile`. A run of pattern
  constants defined together got one comment naming each.
- The book folders' `Makefile`s are generated from `tools/book-template/Makefile`, so
  the help-target comment went into the template and `tools/fill-book-folders.py`
  carried it into all 45 `openstax/osbooks-*/Makefile`s (a second run changed nothing).
- `tools/ci_local.py` is a copy of the shared tool in
  github.com/billsix/runClaudeInContainer (`tasks/reference/ci_local.py`); impo's copy
  matched the older canonical, so it was replaced with the current canonical (one
  comment rewrapped to stay within 88 columns) rather than commented in place.
- Already commented (most of the 174): the remaining `convert.py` patterns, the Trench
  `normalize_master.py`, `over_to_frac.py` and `split_html.py` `CHAPTER` and
  `FRONT_BANNER`, `crossbook.py`'s `IA_REFERENCE`, `pandoc/preprocess.py`'s `_MATH`, and
  the solver's cleanup chain (one comment now covers the lines without one).
- Not touched: `openstax/tooling/tools/cnxml2tex/check_local_annotations.py`, a shared
  copy whose patterns are commented at the canonical source, and the two patterns in the
  exercise-fetch script under `cnxml2tex/`, which the sandbox's privacy guard does not
  let an agent read (it holds a contact address); they are unchecked. The fetched
  upstream checkouts are not tracked, so discovery never saw them.

## Verification

`make help` still prints the target list for the changed `Makefile`s (checked on the
root, `study/`, the template and a generated book folder). `python3 -m py_compile`
passes on the 14 changed Python files, and `ruff check` reports the same nine findings
on them as on `master`. `ruff format --check` passes on 13 of them;
`study/tools/notebooks.py` was already unformatted on `master` and was left so.
