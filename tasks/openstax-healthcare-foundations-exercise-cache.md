# Fetch and commit the exercise cache for Healthcare Foundations

**Status:** blocked

**Blocked on:** the maintainer running `make fetch-exercises` in
`openstax/osbooks-prealgebra-bundle/` (the fetch identifies itself with his contact
address, so the agent does not run it).

**Recheck:** `ls openstax/osbooks-prealgebra-bundle/exercises/*.json | wc -l` is about
190 and `exercises/COPYRIGHT` exists; then `make convert` in that folder reports no
`exercise-uncached`.

**Priority:** 5

**Difficulty:** 2

**Created:** 2026-12-11 (agent, found during the December pin sync,
`tasks/archive/impo/2026/12/11/openstax-sync-upstream-pins-2026-12.md`)

## BLUF

`healthcare-foundations`, the fourth book in `osbooks-prealgebra-bundle` (added upstream
and picked up at the 2026-11-26 sync), embeds 190 OpenStax practice exercises. The
bundle has no exercise cache, so every one of them prints as "Practice exercise
available in the online edition." Done means the bundle folder carries a committed
`exercises/` cache with its `COPYRIGHT` notice and the converter reports no
`exercise-uncached`.

## Context

- The converter's December run reported `190 exercise-uncached` for the bundle; all 190
  links are in modules of `collections/healthcare-foundations.collection.xml`. The other
  three books have none.
- `tasks/reference/openstax/book-inventory.md` said the bundle was "genuine 0-os-embed …
  no caches". That was true of the original three books; it was corrected on 2026-12-11
  to name this book.
- The steps are "Adding a book", step 2, in `openstax/CLAUDE.md`: run
  `make fetch-exercises`, copy `checkout/exercises/*.json` and `media/` (not
  `media-derived/`) to the book folder's `exercises/`, add
  `cp ../tooling/templates/exercises-COPYRIGHT exercises/COPYRIGHT`, rebuild, commit the
  cache with its notice.

## Plan

1. (Maintainer) `make -C openstax/osbooks-prealgebra-bundle fetch-exercises`.
2. (Agent) Copy the cache and its notice into the folder, `make convert` and
   `make dist`, check the count of `exercise-uncached` is 0, update the inventory, and
   commit.
