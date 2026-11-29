# `make books` must never ask for a GitHub user name or password

**Status:** proposed — needs go-ahead
**Priority:** 3 (it stalls an unattended build until someone answers a dialog)
**Difficulty:** 3 (one short environment block in 46 fetch scripts and a few tools)
**Created:** 2026-11-29 (William Emerison Six <billsix@gmail.com>)

## BLUF

On the maintainer's host, `make books` opened a window asking for a GitHub user name and password. The
fetch scripts turn off git's *terminal* prompt but not its *graphical* one (askpass), and Algebra 1's
vanished upstream makes GitHub ask for a login. Done means no git command that `make books` runs can prompt
in any way: a repository that is gone fails at once and the mirror is tried.

## Context

**Read first:** `tools/build-books.sh`, `tools/book-template/fetch.sh`,
`trench/elementary-differential-equations/fetch.sh`, and
`tasks/reference/openstax/algebra-1-upstream-removal.md`.

**What was reported** (the maintainer, 2026-11-29): a pop-up during `make books`; it should run as a batch.

**What `make books` calls:** `tools/build-books.sh`, then per folder `fetch.sh` (only when there is no
`checkout/`), `apply.sh` (local copies), `make dist` (`podman build` and `podman run`; the Makefile's only git
call is `git rev-parse`), and `collect` (local copies). The only git command in that chain that reaches GitHub
is the `git fetch` in `fetch.sh`.

**The cause, as far as it was established on 2026-11-29:**

1. `https://github.com/openstax/osbooks-algebra-1` is gone. GitHub answers an anonymous request for a missing
   repository with a login challenge, so git looks for credentials. An anonymous `git ls-remote` with prompts
   off failed for that upstream only; the other 44 and the Trench repository answered.
2. `fetch.sh` sets `GIT_TERMINAL_PROMPT=0`, whose comment says it makes a missing repository "fail at once
   instead of asking for a user name". Git consults an askpass program (`GIT_ASKPASS`, `core.askPass`, then
   `SSH_ASKPASS`) before the terminal, and that variable does not disable it. A desktop session commonly sets
   one, so the dialog appears. `core.askPass` and `SSH_ASKPASS` were each tested.
3. A credential helper is a second way to open a window, and is also called.

Not established: which program drew the window on the host. `[HOST] env | grep -i askpass; git config
--show-origin --get-regexp 'credential|askpass'` would say; the fix covers both kinds, so it does not wait
on that.

**Reproduced in the sandbox** (git 2.56.1; a fake askpass and a fake helper that log each call; fetching
Algebra 1's pin from the vanished upstream; every run had `GIT_TERMINAL_PROMPT=0`):

| Setting | Asked? |
|---|---|
| as `fetch.sh` does today, `SSH_ASKPASS` set | **yes**: "Username for 'https://github.com':" |
| as today, `core.askPass` set | **yes** |
| plus `GIT_ASKPASS=` (empty), both askpasses set | no |
| plus `GIT_ASKPASS=/bin/false`, `SSH_ASKPASS` set | no |
| `GIT_ASKPASS=`, a credential helper configured | the **helper is still called** |
| `GIT_ASKPASS=`, helper list cleared (`-c credential.helper=`) | no |
| as today, askpass and helper both set in the global git config | **yes, both** |
| the same global config, with the block the plan proposes | no |

**Where else the gap exists:**

- All 45 `openstax/osbooks-*/fetch.sh` are the same text but for names, pins and comments. Each tries the
  upstream and then the mirror. 44 of the 45 mirrors do not answer anonymously (2026-11-29; only Algebra 1's
  does), so a second upstream that vanished would prompt twice. `tools/fill-book-folders.py` does not write
  `fetch.sh`.
- The Trench `fetch.sh` has no protection at all, not even `GIT_TERMINAL_PROMPT=0`.
- Outside `make books`: `tools/bump-pins.sh`, `tools/add-book.sh`, `tools/survey-upstream-books.py` and
  `tools/mirror-upstreams.sh` set only `GIT_TERMINAL_PROMPT=0`.
- `tools/mirror-upstreams.sh push` and `tools/publish-pages.sh` **need** the maintainer's credentials. Their
  pushes must keep prompting.

**A second defect on the same path** (read in the code, not run): when both fetches fail, `fetch.sh` removes
`checkout/.git` and leaves the empty `checkout/`. `tools/build-books.sh` tests only `[ -d "$dir/checkout" ]`,
so the next `make books` skips the fetch and builds an empty checkout. The Trench script leaves its `.git` too,
so running it again reports the checkout as already fetched.

## Goal

`make books` runs unattended on any machine, whatever askpass program or credential helper it has.

## Plan

- [ ] In `tools/book-template/fetch.sh`, before the fetches, export once:
      `GIT_TERMINAL_PROMPT=0`, `GIT_ASKPASS=` (empty: git then skips `core.askPass` and `SSH_ASKPASS`), and
      `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0=` (an empty value clears the
      helper list). Drop the per-command `GIT_TERMINAL_PROMPT=0` and correct the comment. Every repository
      fetched is public, so no credential is lost.
- [ ] Apply the same block to the 45 book scripts with an idempotent script under
      `tasks/adhoc/make-books-never-asks-for-credentials/` (leave pins and comments; keep `+x`), and to the
      Trench script by hand.
- [ ] Same protection for the read-only git calls in `bump-pins.sh`, `add-book.sh`,
      `survey-upstream-books.py` and `mirror-upstreams.sh` (`check`, and the upstream reads of `push`), never
      around a push or `gh`.
- [ ] If question 1 is yes: remove the failed `checkout/` in both kinds of fetch script, only when this run
      created it.
- [ ] Verify with the fake askpass and helper, both set as the user's git config would set them: Algebra 1's
      `fetch.sh` in a scratch copy logs no call and succeeds from the mirror; a copy whose upstream and mirror
      do not exist exits 1 with no call; the Trench script the same.
- [ ] Verify the codemod's second run changes nothing, and that `make algebra-1` builds.
- [ ] `[HOST]` the maintainer runs `rm -rf openstax/osbooks-algebra-1/checkout && make algebra-1` from the
      desktop session that showed the window: no window, PASS. (This deletes that book's fetched checkout
      and its build outputs; the source is fetched again from the mirror.)

## Notes / decisions

- **Not proposed: exporting these only in `tools/build-books.sh`.** It would silence `make books` but not a
  `fetch.sh` run by hand, and the README documents that.
- **Not proposed: pointing Algebra 1 straight at its mirror.** It removes today's trigger only; the next
  upstream to vanish would prompt again.

## Open questions

1. Should this task also fix the leftover empty `checkout/` after a failed fetch (the second defect above)?
   Recommended: yes, it is a few lines in the same scripts.
