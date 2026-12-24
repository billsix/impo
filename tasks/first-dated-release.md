# Cut impo's first release: every book, on a tag named for its date

**Status:** proposed — needs answers to the open questions

**Priority:** 2

**Difficulty:** 4

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## BLUF

Pushing a tag such as `v2026.12.24` should build every book and attach its PDF, EPUB and
zipped HTML to a GitHub Release, as github.com/billsix/programmingFromTheGroundUp does.
The workflow for that is already here and has never run. Done means the version format
is settled, the checks below have passed, the maintainer has pushed the first tag, and
the Release holds three files for every book.

## Context

- **The request (William Emerison Six <billsix@gmail.com>, 2026-12-24):** "make a
  release on tag like we do for programmingFromTheGroundUp, and make a release of all of
  the documents we make, I think they are zipped html, pdf, and epub, of all of the
  books, and then prepare for a release. I think we should use a year and month and day
  for the version number, what do you think?"
- **What exists:** `.github/workflows/release.yml` (written 2026-11-07) runs on a `v*`
  tag. It reads `make -s list-books` (46 folders on 2026-12-24), runs `make <book>` for
  each in a job of its own, and attaches `output/*.pdf`, `*.epub` and `*-html.zip`. A
  book that fails does not stop the others. Its history and the size limits behind it
  are in `tasks/impo-make-target-per-book-and-publish.md`, which this task takes the
  first tag over from; that task keeps the GitHub Pages publish.
- **State on 2026-12-24:** no tag and no release exists, so the download links on every
  book's first page (`releases/latest/download/<book>.pdf` and so on) go nowhere. The
  last five `checks` runs on GitHub passed.
- **The model works:** programmingFromTheGroundUp's `release.yml` ran for `v0.0.1` on
  2026-12-21 and succeeded, with the same steps to free disk space and create the
  Release. It builds one small book, so it says nothing about time or disk here.

## The version number

**A date, `vYYYY.MM.DD`, with zeros kept: `v2026.12.24`, `v2027.01.05`.** This is the
agent's recommendation, and agrees with the maintainer's proposal:

- A version number of software tells a user whether an upgrade can break their code.
  Nothing depends on a book that way; what a reader wants to know is how recent it is.
- With the zeros kept, the tags sort correctly as plain text too.
- `release.yml` starts on `v*`, so it needs no change. A second release on one day adds
  `.1`: `v2026.12.24.1`.
- The day is the day the tag is made, not the day of the upstream content, whose exact
  commits are pinned in this repository at that tag.

**Where it does not apply:** a project whose software people pin keeps semantic versions
for its documents too (github.com/billsix/Programming3DComputerGraphics,
github.com/billsix/geometricalgebra), so that a book and the code it describes carry one
number (William Emerison Six <billsix@gmail.com>, 2026-12-24).

## Plan

1. Write the format into `README.md`, `CLAUDE.md` and the comment in `release.yml`,
   whose examples say `v2026.11.0` now.
2. Prepare, before any tag:
   - Build all 46 folders with `make books` and keep the PASS/FAIL list and the time
     each took. Only three folders have output in the tree now, and a job on GitHub is
     stopped after 6 hours, which has to cover the toolchain image as well as the book.
   - Check that no two folders write a file of the same name, since the Release puts
     them all in one list, and that no file reaches 2 GiB.
   - Check every book's licence against publishing our edition of it, and that the book
     prints its licence and credits
     (`tasks/openstax-books-buildable-forever-source-backup-and-licences.md`).
   - Decide what to do about books with a known gap: Healthcare Foundations has no
     exercise cache (`tasks/openstax-healthcare-foundations-exercise-cache.md`).
   - Run `make ci-local`.
3. `[HOST]`, the maintainer: `git tag vYYYY.MM.DD && git push github vYYYY.MM.DD`.
4. Check the run and the Release: three files for each book, and one download link from
   a book's first page. Correct what only GitHub shows (disk, time, podman), and tag
   again with `.1`.

## If it works

Conditional on step 4 (the maintainer's request, 2026-12-24). None of these is a task
yet:

- **The shared rule**, "a documentation project that is published is versioned by date;
  a project whose software version matters keeps semantic versions, its documents
  included": in github.com/billsix/runClaudeInContainer
  (`tasks/reference/versioning-and-changelogs.md`, and one line in its shared
  `CLAUDE.md`), the copies in github.com/billsix/runCrushInContainer, and the personal
  template in the maintainer's dotfiles repository.
- **A task in github.com/billsix/programmingFromTheGroundUp** to release by date from
  its next release on; its tags so far are `release-0-5` to `release-1-0` and `v0.0.1`.
  `v2026...` is higher than `v0.0.1`, so GitHub's "latest" stays right.

## Open questions

1. Is `vYYYY.MM.DD` with zeros kept (`v2027.01.05`) the format? The agent recommends
   yes.
2. Should the first tag wait for a local `make books` that builds all 46 folders? The
   agent recommends yes: it takes many hours of machine time and none of the
   maintainer's, and finds broken books before the first public release does.
3. Should a book with a known gap still be in the release? The agent recommends yes,
   with the gap named in the release's notes.
