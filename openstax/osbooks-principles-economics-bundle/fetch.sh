#!/bin/bash
# Fetch the pinned, pristine OpenStax content for Principles of Economics into checkout/
# (gitignored). This is the OpenStax-owned layer (collections/ + modules/ +
# media/); the maintainer's toolchain is overlaid on top of it by apply.sh.
# Idempotent: an existing checkout/ is left untouched.
#
# Runnable from anywhere (cd to the script's own dir; only relative paths).
set -euo pipefail
cd "$(dirname "$0")"

# --- the pin -----------------------------------------------------------------
# The head of OpenStax's default branch when this book was added to impo
# (2026-11-28). The pin moves at every sync; this file is the source of truth.
# Synced with the upstream default-branch head on 2026-12-11.
PIN_SHA=3a278d79f1e64a6b61e064a6902870bd6136b97e

# Canonical upstream; the pin is a commit on OpenStax's main history and is
# fetchable there by SHA. If the upstream does not answer or no longer has the
# pin, the fetch falls back to the maintainer's public mirror of the same
# repository (an unmodified copy, upstream's licence and history intact).
UPSTREAM_URL=https://github.com/openstax/osbooks-principles-economics-bundle
MIRROR_URL=https://github.com/billsix/osbooks-principles-economics-bundle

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
    git remote add mirror "$MIRROR_URL"
    # Fetch just the pinned commit (GitHub allows fetching a reachable SHA):
    # upstream first, then the mirror.
    if ! git fetch --depth 1 origin "$PIN_SHA"; then
        echo "fetch.sh: upstream did not provide $PIN_SHA — trying the mirror $MIRROR_URL ..." >&2
        if ! git fetch --depth 1 mirror "$PIN_SHA"; then
            echo "fetch.sh: neither the upstream nor the mirror has $PIN_SHA." >&2
            exit 1
        fi
    fi
    git checkout -q FETCH_HEAD
) || {
    # Leave no half-made checkout behind: the guard above treats one with a .git as
    # already fetched, and tools/build-books.sh fetches only when there is none.
    rm -rf "$made_here"
    exit 1
}
echo "fetch.sh: done. Next: ./apply.sh, then make dist."
