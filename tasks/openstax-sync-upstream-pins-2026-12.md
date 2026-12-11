# Sync every OpenStax pin with upstream (December 2026)

**Status:** authorized — run autonomously on branch `sync-upstream-2026-12`

**Priority:** 4

**Difficulty:** 4

**Created:** 2026-12-11 (William Emerison Six <billsix@gmail.com>: sync impo from
upstream "unsigned in a branch, while I am away for work, using your discretion and
logging any important decisions you made").

## BLUF

Move each book folder's `PIN_SHA` to its upstream default-branch head and prove every
book still converts and builds in PDF, EPUB and HTML. impo carries no patch series, so
nothing is replayed; the sync is the pin move plus the clean build (`CLAUDE.md`,
"Contracts": "Sync with upstream"). Done means every book that moved is green in all
three formats, its `CLAUDE.md` names the new pin, `study/` still passes, everything the
sync could not resolve has its own task, and the work is committed unsigned on the
branch with each judgment call logged below.

## Context

- **Method and tools:** the last sync's record,
  `tasks/archive/impo/2026/11/26/openstax-sync-upstream-pins-2026-11.md` ("How"):
  `tools/bump-pins.sh <book> …` (reads the head with `git ls-remote`, sets `PIN_SHA`
  with a dated line, moves the checkout in place),
  `tools/build-after-sync.sh <log dir> <book> …` (image once, then `./apply.sh`,
  `make convert`, `make dist` per book, three at a time), `tools/sync-pin-docs.py` (each
  book's `CLAUDE.md` names its pin).
- **Mirrors:** `tools/mirror-upstreams.sh check` reports which mirrors hold their pin.
  Pushing them is the maintainer's (his GitHub credentials), so a moved pin's mirror
  check is owed to him, not done here.
- **Known gaps going in:** `osbooks-algebra-1`'s upstream is gone
  (`tasks/openstax-algebra-1-upstream-gone-backup-plan.md`); it stays out of the sync.
  The Pi mirrors' refresh is `tasks/openstax-refresh-pi-mirrors-after-2026-11-sync.md`.
- **Unsigned commits:** every commit on the branch uses `git commit --no-gpg-sign`; the
  repo's signing config is never changed.
- **What upstream changed last time** (a book renamed, a book added to a bundle) is the
  kind of change to look for: a new or renamed collection, removed modules, new markup
  the converter reports as unknown.

## Plan

1. Recon (read-only): `git ls-remote` each upstream against its `PIN_SHA`; list which
   books moved, and what changed (collections added, renamed or removed; media and
   module counts), from blobless bare clones in the scratchpad.
2. Task-add commit on `sync-upstream-2026-12`, then `tools/bump-pins.sh` on the moved
   books and `tools/build-after-sync.sh` on them, logging to `tasks/adhoc/` per the last
   run. Commit the pin moves once their books are green.
3. `tools/sync-pin-docs.py`; `make -C study test` and the prealgebra problem notebooks
   (compare the answer-key mismatch count with the 15 recorded on 2026-11-26).
4. File a task for anything unresolved (an upstream gone, a book that no longer
   converts, a new book in a bundle that needs a decision).
5. `make image-export` in one book folder, and keep the tar (`CLAUDE.md`, "Every pin
   must stay fetchable": the image is the build's last outside dependency).
6. Done-record, archive, the format gate (`make check-format-markdown`) and
   `make ci-local` before asking to merge.

## Decisions log

The maintainer is away; each judgment call made during the run is recorded here with its
reason, in the order made.
