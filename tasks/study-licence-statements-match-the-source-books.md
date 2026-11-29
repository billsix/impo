# Make the licence statements in `study/` match the source books

**Status:** proposed — needs go-ahead
**Priority:** 3 (wrong licence text in generated output; matters as soon as any of it is handed out)
**Difficulty:** 3 (sixteen lines in thirteen files, one shared lookup and its tests)
**Created:** 2026-11-29 (William Emerison Six <billsix@gmail.com>)

## BLUF

`study/` says the OpenStax material it uses is CC BY 4.0. The books it uses are CC BY-NC-SA 4.0, so the
generated notebooks omit the NonCommercial and ShareAlike terms. Done means every licence statement in
`study/` names the licence its source book declares, the generators look it up in one place (a book with
no known licence is an error), and `make -C study test` passes.

## Context

- **Read first:** `study/CLAUDE.md` ("Contracts", Licensing); `tasks/reference/openstax/book-inventory.md`
  ("Licences", the per-book table); "License" in the root `CLAUDE.md`.
- **Why it is wrong:** `study/` was written 2026-11-21, when impo's docs called OpenStax content CC BY 4.0.
  The correction of 2026-11-26 (`tasks/openstax-books-buildable-forever-source-backup-and-licences.md`)
  did not touch `study/`. Found 2026-11-29 while reading the archived tasks.
- **The books:** Prealgebra 2e, Elementary Algebra 2e and Intermediate Algebra 2e are in
  `osbooks-prealgebra-bundle`. The inventory lists that bundle, `osbooks-college-algebra-bundle` and
  `osbooks-calculus-bundle`, which together hold every book in `crossbook.BOOKS`, as CC BY-NC-SA 4.0. The
  inventory was read for this task; the collection XML was not (that checkout is not on this machine).
- **How the toolchain does it:** `licence_from_url` and `LICENCES` in
  `openstax/tooling/tools/cnxml2tex/convert.py` read the licence a collection declares and raise on an
  unknown one. `crossbook.BOOKS` (`openstax/tooling/tools/cnxml2tex/crossbook.py`), which
  `study/tools/studytex.py` imports, holds only a slug and a title per book.
- **Constraint:** tests and cliff notes build without any book checkout, so a lookup that reads the
  collection XML cannot serve them; only the notebooks need a converted book.
- No `study/tests/` file asserts licence text, and neither the bank's JSON nor the quiz contains it.
  Generated output is git-ignored, so old copies have to be regenerated.

The statements, from `git grep -nE "CC[ -]BY|creativecommons" -- study` (2026-11-29):

| File | What it is |
|---|---|
| `study/tools/notebooks.py` (the notebook header; the module docstring) | **generated output**: restates OpenStax exercises |
| `study/tools/cliffnotes.py`, `guide_tex` (two lines) | **generated output**: rules summarize a book's chapters |
| `study/tools/literacy.py`, `LICENSE_NOTE` | **generated output**: review pointers that cite books |
| `study/bank/{prealgebra,algebra-1,algebra-2,geometry}.toml` | header comments |
| `study/cliffnotes/{prealgebra,algebra-1,algebra-2,geometry}.toml` | header comments |
| `study/CLAUDE.md` (two lines), `study/README.md` | docs |

## Goal

Every PDF, notebook and document `study/` holds or produces states the licence of the book it draws on, and
a book added later cannot inherit a wrong statement from a hardcoded string.

## Plan

- [ ] Confirm the licence of each book in `crossbook.BOOKS` from its collection XML (fetch the three bundles
      or read them at the pin).
- [ ] Put the licence per book in one place that needs no checkout and that `study/tools/` can import
      (proposed: beside `crossbook.BOOKS`), reusing the names and URLs in `LICENCES`; raise on an unknown
      book. `crossbook.py` is shared toolchain, so also run `make -C openstax/tooling type-check`.
- [ ] Use it in `notebooks.py` (per book), `cliffnotes.py` (per guide: `based_on` is free text, so a guide
      needs a book code) and `literacy.py` (its note covers several books).
- [ ] Say in each notebook that the restated exercises were adapted, and name the licence the notebook
      itself carries.
- [ ] Correct the TOML comments, `study/CLAUDE.md` and `study/README.md`.
- [ ] Test that a notebook header and a cliff-notes guide name the source book's licence and that an unknown
      book raises.
- [ ] Verify: `make -C study test`; regenerate the literacy tests, the cliff notes and the Prealgebra
      notebooks and read one of each; the `git grep` above finds no CC BY 4.0 claim about a CC BY-NC-SA book.

## Notes / decisions

- The archived 2026-11-21 study records also say CC BY 4.0. They record what was built then, and this
  task leaves them alone.

## Open questions

1. Should the cliff-notes PDFs, whose rules boxes summarize OpenStax chapters, be offered as a whole under
   CC BY-NC-SA 4.0, with the newly written examples and practice problems still MIT? Recommended: yes, the
   cautious reading (not legal advice). The notebooks need no such decision: they restate the exercises.
