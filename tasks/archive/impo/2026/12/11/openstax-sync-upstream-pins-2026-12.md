# Sync every OpenStax pin with upstream (December 2026)

**Status:** done 2026-12-11, on branch `sync-upstream-2026-12` (unsigned commits)

**Created:** 2026-12-11 (William Emerison Six <billsix@gmail.com>: sync impo from
upstream "unsigned in a branch, while I am away for work, using your discretion and
logging any important decisions you made").

## What was done

Eight of the 45 books had moved upstream. Their pins were moved to the upstream
default-branch heads with `tools/bump-pins.sh`. All eight then converted and built in
PDF, EPUB and HTML with `tools/build-after-sync.sh`, and their `CLAUDE.md` files name
the new pins (`tools/sync-pin-docs.py`, after a fix).

- **Books:** biology-bundle, calculus-bundle, introduction-sociology, prealgebra-bundle,
  principles-economics-bundle, principles-marketing, psychology,
  university-physics-bundle.
- **Unchanged:** the other 36 books were already current. algebra-1's upstream is still
  gone (`tasks/openstax-algebra-1-upstream-gone-backup-plan.md`).
- **Verification:**
  - `study/` still passes, and the Prealgebra 2e answer-key mismatches are 15, as
    before.
  - The toolchain image was exported to
    `openstax/osbooks-psychology/impo-openstax-toolchain-12-11-2026_12-59-34.tar` (6.7
    GB, gitignored), kept for offline builds as `CLAUDE.md` asks.
- **Commits:**
  - `a63dd986`: the `sync-pin-docs.py` fix.
  - `bcb54253`: the pins and the book docs.
  - `f659ba66`: the Healthcare Foundations exercise task and the inventory correction.
  - `6761aa4d`: the mismatch list.

## Owed to the maintainer

- **Push the mirrors.** `tools/mirror-upstreams.sh check` on 2026-12-11 found 44 of 45
  mirrors missing or without their pin, including all eight moved pins; only algebra-1's
  mirror exists. That push was already owed
  (`CREATE=1 bash tools/mirror-upstreams.sh push`; tracked in
  `tasks/openstax-books-buildable-forever-source-backup-and-licences.md`). This sync is
  not "finished" by `CLAUDE.md`'s rule until it is done.
- **Fetch the Healthcare Foundations exercises:**
  `tasks/openstax-healthcare-foundations-exercise-cache.md`.

## Decisions log

Each judgment call made during the run, with its reason, in the order made.

1. **Scope: the eight books whose upstream moved** (recon 2026-12-11, `git ls-remote`
   against each `fetch.sh` `PIN_SHA`): biology-bundle, calculus-bundle,
   introduction-sociology, prealgebra-bundle, principles-economics-bundle,
   principles-marketing, psychology, university-physics-bundle. Thirty-six were already
   at their upstream head and were not rebuilt (nothing in them changed); algebra-1's
   upstream is still gone and stays out. Every upstream change is a module or media
   edit: no collection added, renamed or removed, and no module added or removed
   (prealgebra-bundle 40 modules, calculus-bundle and university-physics-bundle 24 each,
   psychology 6, biology-bundle 4, the rest 1 or 2). So no bundle needs a decision about
   a new book.
2. **The build passed for all eight**: `tools/bump-pins.sh` moved the pins and the
   checkouts, and `tools/build-after-sync.sh` ran apply, `make convert` and `make dist`
   for each, every step PASS (12:38 to 12:54, the image already built). The lualatex
   runs used `-halt-on-error` and none halted. The logs were kept in the session's
   scratch directory, not committed.
3. **The converter's fallback notices were compared with each book's record, not with
   last month's list** (most of these books were not in the November sync). psychology
   `inline:label` 178 and biology-bundle `inline:label` 741 plus one `inline:preformat`
   are the usual kind; principles-marketing's `inline:cite` 893, `inline:note` 893 and
   `inline:para` 4 are the counts recorded when the book was added
   (`tasks/archive/impo/2026/11/28/openstax-add-book-principles-marketing.md`).
4. **prealgebra-bundle's 190 `exercise-uncached` got a task**,
   `tasks/openstax-healthcare-foundations-exercise-cache.md` (blocked on the
   maintainer's `make fetch-exercises`). All 190 links are in `healthcare-foundations`,
   the book upstream added to the bundle at the 2026-11 pin; this sync's upstream edits
   touched no exercise link. `tasks/reference/openstax/book-inventory.md` said the
   bundle had no embedded exercises, which predates that book; the line now names it.
5. **`tools/sync-pin-docs.py` had stopped matching any book.** A Markdown rewrap had put
   a line break inside "OpenStax's default branch", and the patterns matched single
   spaces only, so every book printed "NO PIN SENTENCE FOUND" and none was updated. The
   patterns now accept any whitespace between words; the run updated the eight moved
   books, and a second run reports all 45 current.
6. **`study/` still passes.** `make -C study test` exit 0 (the four question banks, 0
   problems). `make -C study problem-notebooks BOOK=prealgebra-2e`: 61 notebooks, all
   executed, 1,187 answers checked, **15 mismatches, the same count as November**.
   Upstream edited 40 prealgebra-bundle modules, so the count alone could hide one
   mismatch fixed and another made; the November 15 were never listed, so they could not
   be compared one by one. The list is now recorded in
   `tasks/study-prealgebra-answer-key-mismatches.md` (Context) for the next sync.
7. **The mirror check was run, not the push.** See "Owed to the maintainer" above.
8. **One format check ran while another repo's image was building.**
   `make check-format-markdown` builds the lean tooling image first (`dnf`), and it ran
   while imps's OcarinaOfTime AppImage image was building. That build uses Ubuntu's apt,
   not the shared dnf cache, so the one-build-at-a-time rule's hazard did not apply; it
   is logged because the rule was not followed.
