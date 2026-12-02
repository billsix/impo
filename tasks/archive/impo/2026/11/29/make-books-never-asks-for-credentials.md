# `make books` never asks for a GitHub user name or password

**Done 2026-11-29** (agent. Reported and approved by William Emerison Six
<billsix@gmail.com>, 2026-11-29: "a pop up prompted me for a github username and
password. it shouldn't it should be a batch thing").

## What was wrong

- **The trigger:** `https://github.com/openstax/osbooks-algebra-1` is gone, and GitHub
  answers an anonymous request for a missing repository with a login challenge. The
  other 44 upstreams and the Trench repository answered anonymously.
- **The bug:** `fetch.sh` set only `GIT_TERMINAL_PROMPT=0`. Git asks a credential helper
  first, then an askpass program (`GIT_ASKPASS`, `core.askPass`, `SSH_ASKPASS`), then
  the terminal; that variable stops only the last. Of everything `make books` calls, the
  `git fetch` in `fetch.sh` is the only git command that reaches GitHub. Which program
  drew the window on the maintainer's host was not established.
- **A second defect on the same path:** after a failed fetch the scripts left
  `checkout/` behind, and `tools/build-books.sh` fetches only when there is none, so the
  next run would have built an empty one.

## What changed

- The template's and the 45 books' `fetch.sh` (by a one-off script, deleted with the
  archive commit) and the Trench book's (by hand) export `GIT_TERMINAL_PROMPT=0`,
  `GIT_ASKPASS=` (empty: git then skips `core.askPass` and `SSH_ASKPASS`) and a
  `GIT_CONFIG_COUNT` entry that clears the credential helpers.
- On a failed fetch they remove the `checkout/` this run created; one that was already
  there keeps its files and loses only the new `.git`. The maintainer decided this
  belonged in the task.
- `tools/bump-pins.sh`, `tools/add-book.sh`, `tools/survey-upstream-books.py` and the
  anonymous reads of `tools/mirror-upstreams.sh` got the same protection. The mirror
  push, `gh` and `tools/publish-pages.sh` are untouched and may still ask.

## Options not taken

- Exporting the settings only in `tools/build-books.sh`: a `fetch.sh` run by hand would
  still have asked.
- Pointing Algebra 1 straight at its mirror: the next upstream to vanish would have
  asked again.

## Verification (2026-11-29, git 2.56.1)

Run with a global git config naming a fake askpass, a fake credential helper and a fake
per-URL helper, and `SSH_ASKPASS` set, each logging every call:

| Run | Calls logged | Result |
| -- | -- | -- |
| Algebra 1's script before the change | 3 (helper twice, askpass once) | fetched from the mirror |
| Algebra 1's script after | 0 | fetched from the mirror, at the pin |
| a copy whose upstream and mirror do not exist | 0 | exit 1, no `checkout/` left |
| the same with a `checkout/` already there | 0 | exit 1, its file kept, no `.git` |
| Trench | 0 | fetched at the pin |
| a Trench copy whose repository does not exist | 0 | exit 1, no `checkout/` left |
| `mirror-upstreams.sh check`, `add-book.sh`, `bump-pins.sh`, the survey's `answers()` on missing repositories | 0 | each failed as it should |

- `make algebra-1` in a fresh worktree of this branch under the same config: PASS (403
  s), 0 calls.
- The one-off script's second run rewrote 0 files; apart from names, pins and comments
  the 45 scripts are one text; every script kept its mode and passes `bash -n`.

## Not done

- **The run on the host, from the desktop session that showed the window,** is the
  maintainer's: a build whose Algebra 1 folder has no `checkout/`.
- The other 44 book scripts were not run: they are the same text as Algebra 1's.
- 44 of the 45 mirrors did not answer anonymously that day; pushing them is
  `tasks/openstax-books-buildable-forever-source-backup-and-licences.md`.

## Recorded

Root `CLAUDE.md` ("Contracts"), `openstax/CLAUDE.md` ("Per-book folder contract").
