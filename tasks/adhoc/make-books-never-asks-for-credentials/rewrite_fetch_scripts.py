"""Give the template's and every OpenStax book's fetch.sh the no-prompt settings and the
failed-fetch cleanup. Pins, names and the other comments are left alone, and a second run
changes nothing.

    python3 tasks/adhoc/make-books-never-asks-for-credentials/rewrite_fetch_scripts.py
"""

from __future__ import annotations

import pathlib

ROOT: pathlib.Path = pathlib.Path(__file__).resolve().parents[3]

# (old text, new text); each old text occurs exactly once in an unconverted script.
REPLACEMENTS: list[tuple[str, str]] = [
    (
        """CHECKOUT=checkout

if [ -e "$CHECKOUT/.git" ]; then
""",
        """CHECKOUT=checkout

# Never ask for credentials: everything fetched here is public, and GitHub answers
# a request for a repository that is gone with a login challenge. These turn off
# the terminal prompt, the askpass programs (the empty GIT_ASKPASS overrides
# core.askPass and SSH_ASKPASS) and the credential helpers (the empty value clears
# the list), so such a fetch fails at once.
export GIT_TERMINAL_PROMPT=0 GIT_ASKPASS=
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0=

if [ -e "$CHECKOUT/.git" ]; then
""",
    ),
    (
        """git init -q "$CHECKOUT"
(
""",
        """# What to remove if the fetch fails: all of checkout/ when this run creates it.
made_here="$CHECKOUT"
[ -e "$CHECKOUT" ] && made_here="$CHECKOUT/.git"
git init -q "$CHECKOUT"
(
""",
    ),
    (
        """    # upstream first, then the mirror. GIT_TERMINAL_PROMPT=0 makes a repository
    # that is gone fail at once instead of asking for a user name.
    if ! GIT_TERMINAL_PROMPT=0 git fetch --depth 1 origin "$PIN_SHA"; then
""",
        """    # upstream first, then the mirror.
    if ! git fetch --depth 1 origin "$PIN_SHA"; then
""",
    ),
    (
        """        if ! GIT_TERMINAL_PROMPT=0 git fetch --depth 1 mirror "$PIN_SHA"; then
""",
        """        if ! git fetch --depth 1 mirror "$PIN_SHA"; then
""",
    ),
    (
        """    # Leave no half-made repository behind: the guard above treats a checkout
    # with a .git as already fetched.
    rm -rf "$CHECKOUT/.git"
""",
        """    # Leave no half-made checkout behind: the guard above treats one with a .git as
    # already fetched, and tools/build-books.sh fetches only when there is none.
    rm -rf "$made_here"
""",
    ),
]


def converted(text: str, script: pathlib.Path) -> str:
    """The script's text with every replacement made, or unchanged when already converted."""
    if all(new in text for _, new in REPLACEMENTS):
        return text
    for old, new in REPLACEMENTS:
        if text.count(old) != 1:
            raise ValueError(f"{script}: expected one occurrence of {old!r}")
        text = text.replace(old, new)
    return text


def main() -> None:
    """Convert the template and the book scripts, and report how many changed."""
    changed: int = 0
    for script in [
        ROOT / "tools/book-template/fetch.sh",
        *sorted((ROOT / "openstax").glob("osbooks-*/fetch.sh")),
    ]:
        before: str = script.read_text()
        after: str = converted(before, script)
        if after != before:
            script.write_text(after)
            changed += 1
    print(f"{changed} files rewritten")


if __name__ == "__main__":
    main()
