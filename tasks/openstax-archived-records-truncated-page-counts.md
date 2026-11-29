# Correct two archived records whose PDF page counts were truncated

**Status:** in progress — approved 2026-11-29
**Priority:** 8 (cosmetic: the current docs are already right)
**Difficulty:** 1
**Created:** 2026-11-29 (William Emerison Six <billsix@gmail.com>)

## BLUF

Two archived book records give PDFs of "2 pages" and "1 pages" for books of thousands of pages. Done means
each table cell carries a real count with a note of which build it is from.

## Context

- **The two cells** (the table under "What was added"):
  - `tasks/archive/impo/2026/11/27/openstax-add-book-life-liberty-and-pursuit-happiness.md`: "2 pages"
  - `tasks/archive/impo/2026/11/27/openstax-add-book-neuroscience.md`: "1 pages"
- **Current docs are right:** the books' `CLAUDE.md` files and `tasks/reference/openstax/book-inventory.md`
  say 3,360 and 1,125. Commit `b0bf2c2f` (2026-11-27) re-read the counts after the wrapping-tables rebuild and
  names both errors; it did not change the archived records.
- **What git history holds:**

| Book | First build, no exercises | The record's build, with exercises | After the wrapping-tables rebuild |
|---|---|---|---|
| Life, Liberty, and the Pursuit of Happiness | 2,484 (`82a18626`) | recorded as "2" (`f43cb6e1`) | 3,360 (`b0bf2c2f`) |
| Introduction to Behavioral Neuroscience | 1,114 (`82990183`) | recorded as "1" (`d19c7eb5`) | 1,125 (`b0bf2c2f`) |

- **So 3,360 and 1,125 are not the missing numbers:** they come from a later build of the same day. The true
  count of the middle build is not in git. The likely cause is a count cut at its thousands comma; the code
  that did it was not found in the repository.
- A search of `tasks/archive/impo/2026/11/` for single-digit page counts found only these two.

## Goal

A reader of either archived record sees a true page count.

## Plan

- [ ] Life, Liberty: replace "2 pages" with "3,360 pages (rebuilt later on 2026-11-27)".
- [ ] Neuroscience: replace "1 pages" with "1,125 pages (rebuilt later on 2026-11-27)".
- [ ] Verify: `git grep -nE "\| [0-9] pages" -- tasks/archive` prints nothing.

## Notes / decisions

- The conventions freeze `tasks/review/` records; they do not say archived tasks are frozen, so this edits them in place.

## Open questions

None.
