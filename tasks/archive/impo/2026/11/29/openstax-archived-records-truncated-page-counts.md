# Two archived records whose PDF page counts were truncated are corrected

**Done 2026-11-29** (agent. Found the same day while reading the archived tasks; approved by William Emerison
Six <billsix@gmail.com>, 2026-11-29: "do all three").

## What was wrong

The "What was added" tables of `tasks/archive/impo/2026/11/27/openstax-add-book-life-liberty-and-pursuit-happiness.md`
and `tasks/archive/impo/2026/11/27/openstax-add-book-neuroscience.md` gave PDFs of "2 pages" and "1 pages". Commit
`b0bf2c2f` had corrected the books' `CLAUDE.md` files and the inventory, and not these two records. The likely
cause is a count cut at its thousands comma; the code that did it was not found.

## What changed

The cells read "3,360 pages (rebuilt later on 2026-11-27)" and "1,125 pages (rebuilt later on 2026-11-27)".

The label matters: those are the counts after the wrapping-tables rebuild. The count of the build each record
describes, with exercises and before that rebuild, is not in git. The first builds, without exercises, had
2,484 pages (`82a18626`) and 1,114 (`82990183`).

## Verification

`git grep -nE "\| [0-9] pages" -- tasks/archive` printed nothing after the change.
