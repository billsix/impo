#!/bin/bash
# Fetch the pinned, pristine Trench "Elementary Differential Equations" LaTeX
# source into checkout/ (gitignored). This is the content layer — the three .tex
# masters (main / boundary-value / student manual), wtrench.sty, and the EPS/
# figures. The OpenStax house style (osbook.cls) + the trench restyle shim are
# overlaid on top by apply.sh.
#
# Idempotent: an existing checkout/ is left untouched.
# Runnable from anywhere (cd to the script's own dir; only relative paths).
set -euo pipefail
cd "$(dirname "$0")"

# --- the pin -----------------------------------------------------------------
# HEAD of the maintainer's copy as of 2026-09-19 — the source this port is made
# against. Trench's book is native LaTeX; github.com/billsix carries the copy.
PIN_SHA=a7c17e34ee0326ff97824d166a1dc91547f8f2e7
UPSTREAM_URL=https://github.com/billsix/differentialEquationsTrench

CHECKOUT=checkout

# Never ask for credentials: everything fetched here is public, and GitHub answers
# a request for a repository that is gone with a login challenge. These turn off
# the terminal prompt, the askpass programs (the empty GIT_ASKPASS overrides
# core.askPass and SSH_ASKPASS) and the credential helpers (the empty value clears
# the list), so such a fetch fails at once.
export GIT_TERMINAL_PROMPT=0 GIT_ASKPASS=
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0=

if [ -e "$CHECKOUT/.git" ]; then
    echo "fetch.sh: $CHECKOUT/ already exists — leaving it untouched."
    echo "          (delete it and re-run to refetch at $PIN_SHA)"
    exit 0
fi

echo "fetch.sh: fetching $UPSTREAM_URL @ $PIN_SHA -> $CHECKOUT/ ..."
# What to remove if the fetch fails: all of checkout/ when this run creates it.
made_here="$CHECKOUT"
[ -e "$CHECKOUT" ] && made_here="$CHECKOUT/.git"
git init -q "$CHECKOUT"
(
    cd "$CHECKOUT"
    # Sandbox gitconfig enables commit signing, which fails here and would abort
    # any later git operation; disable it repo-locally (never globally).
    git config commit.gpgsign false
    git remote add origin "$UPSTREAM_URL"
    # Fetch just the pinned commit (GitHub allows fetching a reachable SHA).
    # Chained with &&, because `set -e` does not apply before the || below.
    git fetch --depth 1 origin "$PIN_SHA" &&
        git checkout -q FETCH_HEAD
) || {
    # Leave no half-made checkout behind: the guard above treats one with a .git as
    # already fetched, and tools/build-books.sh fetches only when there is none.
    rm -rf "$made_here"
    exit 1
}
echo "fetch.sh: done. Next: ./apply.sh, then make pdf."
