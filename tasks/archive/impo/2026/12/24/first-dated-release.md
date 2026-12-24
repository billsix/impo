# impo's first release, prepared: every book, on a tag named for its date

**Status:** done 2026-12-24 (go-ahead: William Emerison Six <billsix@gmail.com>,
2026-12-24). Pushing the tag and checking the Release:
`tasks/check-the-first-release-on-github.md`.

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## Request (William Emerison Six <billsix@gmail.com>, 2026-12-24)

"make a release on tag like we do for programmingFromTheGroundUp, and make a release of
all of the documents we make, I think they are zipped html, pdf, and epub, of all of the
books, and then prepare for a release. I think we should use a year and month and day
for the version number, what do you think?" And: "start the work, even the make books
yourself, to see where there may be issues".

## Decided (William Emerison Six <billsix@gmail.com>, 2026-12-24)

1. The tag is `vYYYY.MM.DD`, zeros kept, so that tags sort correctly as text; a second
   one on a day adds `.1`. A reader wants to know how recent a book is, and nothing
   depends on its version. The day is the day of the tag.
2. Projects whose software version matters keep semantic versions for their documents:
   github.com/billsix/Programming3DComputerGraphics and
   github.com/billsix/geometricalgebra.
3. A book with a known gap is in the release, the gap named in the notes.

## What was done

- **All 46 folders were built** with `tools/build-books.sh`, six at a time: 46 PASS, 72
  books, 216 files (a PDF, an EPUB and a zipped web edition each), 24.3 GB. The largest
  file is 512 MB (`anatomy-and-physiology-2e.pdf`; the limit for a Release file is 2
  GiB), and the slowest folder took 35 minutes (`college-algebra-bundle`; a job on
  GitHub may take 6 hours, the toolchain image included).
- **`.github/workflows/release.yml` was rewritten**, and has not run on GitHub yet. It
  collected every book on one runner before making the Release, and 24 GB would probably
  not have fit there. Each book's job now attaches its own files to a draft Release, and
  the last job publishes it. The text of the Release is `.github/release-notes.md`.
- **Healthcare Foundations' exercises were not committed**, so a fresh clone would have
  built it without them. They are now
  (`tasks/archive/impo/2026/12/24/openstax-healthcare-foundations-exercise-cache.md`).
- **Every pin can be fetched** without credentials: 45 folders from their upstream, and
  algebra-1, whose upstream is gone, from the maintainer's mirror. The mirrors of the
  other 44 OpenStax folders do not hold their pins yet
  (`tasks/openstax-books-buildable-forever-source-backup-and-licences.md`).
- **Every PDF prints the licence that its source declares**, checked for all 72.
- **A fresh clone builds the same books**: `prealgebra-bundle`, `algebra-1` (from the
  mirror) and `physics` were built from one, and Healthcare Foundations, Algebra 1 and
  Physics have the same number of pages as here, with no exercise missing in the first
  two.
- `make ci-local` passed.
