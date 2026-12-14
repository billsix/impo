# Push the OpenStax mirrors so the December 2026 sync is finished

**Status:** blocked

**Blocked on:** the maintainer running `CREATE=1 bash tools/mirror-upstreams.sh push`
from the impo root on a machine with his GitHub credentials (the push needs his account,
so the agent does not run it).

**Recheck:** `bash tools/mirror-upstreams.sh check` prints no
`MIRROR MISSING OR LACKS THE PIN` line.

**Priority:** 2 (required: impo's rules say a sync is not finished until each moved pin
is fetchable from its mirror)

**Difficulty:** 1

**Created:** 2026-12-12 (William Emerison Six <billsix@gmail.com>: make a task for the
required push, "44 of the 45 mirrors are missing, including all eight books that just
moved").

## BLUF

The December 2026 sync moved eight book pins, but none of those pins can be fetched from
the maintainer's GitHub mirrors yet: on 2026-12-11 `tools/mirror-upstreams.sh check`
found 44 of the 45 mirrors missing or without their pin (only algebra-1's exists). By
`CLAUDE.md` ("Every pin must stay fetchable without the upstream") the sync is not
finished until they are. Done means the check reports every mirror present at its pin.

## Context

- **The rule:** root `CLAUDE.md`, "Every pin must stay fetchable without the upstream".
  `fetch.sh` falls back to `https://github.com/billsix/<book>` when the upstream is
  gone, so a missing mirror is a book that stops building the day its upstream
  disappears (as `osbooks-algebra-1` did on 2026-11-26).
- **The sync:** `tasks/archive/impo/2026/12/11/openstax-sync-upstream-pins-2026-12.md`
  (on branch `sync-upstream-2026-12` until it is merged), "Owed to the maintainer".
- **The eight moved books:** biology-bundle, calculus-bundle, introduction-sociology,
  prealgebra-bundle, principles-economics-bundle, principles-marketing, psychology,
  university-physics-bundle.
- **The older, wider task:** the same push for all 44 folders has been owed since
  2026-11-26, in `tasks/openstax-books-buildable-forever-source-backup-and-licences.md`
  ("Still open"). One push clears both; this task exists so the December sync's own debt
  is tracked.
- **The tool:** `tools/mirror-upstreams.sh` (its header documents `MIRROR_DIR`,
  `BUNDLE_DIR` and `CREATE=1`; `CREATE=1` needs `gh` logged in).

## Plan

1. (Maintainer) From the impo root: `CREATE=1 bash tools/mirror-upstreams.sh push`.
   Optionally set `BUNDLE_DIR=<dir>` for an offline bundle of each repository as well.
2. (Agent) `bash tools/mirror-upstreams.sh check`; expect no missing line. Then update
   "Still open" in
   `tasks/openstax-books-buildable-forever-source-backup-and-licences.md`, refresh the
   survey table (`tools/survey-upstream-books.py`, output in
   `tasks/reference/openstax/upstream-book-repositories.md`), and archive this task.
