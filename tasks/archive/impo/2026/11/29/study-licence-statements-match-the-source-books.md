# The licence statements in `study/` match the source books

**Done 2026-11-29** (agent. Found the same day while reading the archived tasks;
approved by William Emerison Six <billsix@gmail.com>, 2026-11-29: "do all three").

## What was wrong

`study/` was written 2026-11-21, when impo's docs called OpenStax content CC BY 4.0, and
the correction of 2026-11-26
(`tasks/openstax-books-buildable-forever-source-backup-and-licences.md`) did not touch
it. Sixteen lines in thirteen files said CC BY 4.0, three of the files being generators
whose notebooks, cliff notes and tests repeated it. The collection XML of all eight
books in `crossbook.BOOKS`, read at their pins on 2026-11-29, declares CC BY-NC-SA 4.0.

## Decision (William Emerison Six <billsix@gmail.com>, 2026-11-29)

The cliff-notes PDFs as a whole are offered under CC BY-NC-SA 4.0, with the newly
written examples and practice problems also available under MIT (the cautious reading;
not legal advice).

## What changed

- **`BOOK_LICENCES` and `book_licence`** in
  `openstax/tooling/tools/cnxml2tex/crossbook.py` record the licence per book code. It
  is written down, not read from the XML, because tests and cliff notes build without
  the books' checkouts. A code with none recorded raises `KeyError`, and a test requires
  the two tables to name the same books.
- **`openstax/tooling/tools/cnxml2tex/licences.py`** (new) holds `LICENCES` and
  `licence_from_url`, moved from `convert.py`, which imports `crossbook.py` and so could
  not be imported by it.
- **`study/tools/notebooks.py`** names the book's licence, says the exercises were
  adapted, and says the notebook is under the same licence.
  **`study/tools/cliffnotes.py`** states the decision above; a guide names its book's
  code in a new `book` field, and a guide with only one of `book` and `based_on` fails
  the check. **`study/tools/literacy.py`** lists the licences of the books its review
  pointers cite.
- The TOML header comments, `study/CLAUDE.md` and `study/README.md`.
- Three tests in `study/tests/test_study.py`, one in the toolchain's
  `test_crossbook.py`, and doctests.

## Verification (2026-11-29, nested)

- `make -C study test`: exit 0, 24 tests, every bank and guide 0 problems.
- `make -C openstax/tooling type-check`: exit 0, 83 tests.
- `tools/compare-converter-output.sh` over the three fetched books (Additive
  Manufacturing, Algebra 1, the Prealgebra bundle): 1,294 files, 0 differ.
- `make -C study literacy-tests cliff-notes` and the Prealgebra 2e notebooks rebuilt: 60
  notebooks, all executed, 15 answer-key mismatches as before. Read: the prealgebra and
  geometry guides' opening notes, the closing notes of a test and a key, and one
  notebook's header. Searching the generated `.tex`, `.py` and `.ipynb` files found no
  CC BY 4.0 claim.

## Left as it is

- Copies generated before this date still carry the old text.
- The archived 2026-11-21 study records say CC BY 4.0, as was built then.
- Nothing compares `BOOK_LICENCES` with the XML when a pin moves; `openstax/CLAUDE.md`
  says to re-read it.

## Recorded

`study/CLAUDE.md` ("Contracts", Licensing), `openstax/CLAUDE.md` ("The shared
toolchain"), `study/README.md`.
