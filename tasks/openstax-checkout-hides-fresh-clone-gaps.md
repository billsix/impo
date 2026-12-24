# A local build can use content that a fresh clone would not have

**Status:** proposed — needs go-ahead

**Priority:** 4

**Difficulty:** 2

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## BLUF

`tools/build-books.sh` builds from whatever is in a folder's gitignored `checkout/`. Two
differences from a fresh clone, such as the one GitHub releases from, pass without a
message. Done means the build reports both, naming the folder and the command that
corrects it.

## Context

Both were found on 2026-12-24 while preparing the first release:

1. **An old pin.** `fetch.sh` leaves an existing `checkout/` alone, even when it is not
   at `PIN_SHA`. Physics was at an earlier commit, and three folders (contemporary
   mathematics, introduction to Python programming, writing guide) had files but no
   commit at all.
2. **An exercise cache that is not committed.** Healthcare Foundations had 190 exercises
   in `checkout/exercises/` and none in the repository.

## Plan

1. In `tools/build-books.sh`, before a folder is built, compare
   `git -C checkout rev-parse HEAD` with the folder's `PIN_SHA`, and the names in
   `checkout/exercises/` with those in `exercises/`.
2. Report a difference as a warning in the summary, not a failure: working on a newer
   pin before committing it is a normal step of a sync.

## Open questions

1. Should `fetch.sh` move an existing checkout to the pin by itself? Recommended: no,
   since a checkout may hold work in progress; the warning is enough.
