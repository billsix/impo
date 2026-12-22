"""Make each OpenStax book's CLAUDE.md name the pin its fetch.sh carries.

A book's CLAUDE.md states the pin in its "The pin" section. When that hash differs from PIN_SHA in
the book's fetch.sh, rewrite the sentence so the current pin leads and the original port base is
kept as history. The sentence may be wrapped anywhere (the patterns match any whitespace
between words). Idempotent: a second run changes nothing.

    python3 tools/sync-pin-docs.py
"""

import pathlib
import re

ROOT: pathlib.Path = pathlib.Path(__file__).resolve().parents[1]
ORIGINAL: re.Pattern[str] = re.compile(
    r"`fetch\.sh`\s+pins\s+\*\*`([0-9a-f]{40})`\*\*\s+—\s+the\s+merge-base\s+where\s+the\s+"
)
# ORIGINAL, CURRENT: the two wordings of a book CLAUDE.md's pin sentence,
# "`fetch.sh` pins **`SHA`** — the merge-base where the ..." and "..., the head
# of OpenStax's default branch" (group 1 the 40-hex SHA). PIN: the PIN_SHA= line of
# fetch.sh (group 1 the SHA).
CURRENT: re.Pattern[str] = re.compile(
    r"`fetch\.sh`\s+pins\s+\*\*`([0-9a-f]{40})`\*\*,\s+the\s+head\s+of\s+OpenStax's\s+default\s+branch"
)
PIN: re.Pattern[str] = re.compile(r"^PIN_SHA=([0-9a-f]{40})", re.MULTILINE)


def main() -> None:
    """Rewrite every book doc whose stated pin is stale and report one line per book."""
    for doc in sorted(ROOT.glob("openstax/osbooks-*/CLAUDE.md")):
        pin_match: re.Match[str] | None = PIN.search(
            (doc.parent / "fetch.sh").read_text()
        )
        assert pin_match is not None, doc
        pin: str = pin_match.group(1)
        text: str = doc.read_text()
        original: re.Match[str] | None = ORIGINAL.search(text)
        current: re.Match[str] | None = CURRENT.search(text)
        if original is not None and original.group(1) != pin:
            lead: str = (
                f"`fetch.sh` pins **`{pin}`**, the head of OpenStax's default branch\n"
                "at the last sync (the pin moves at every sync; `fetch.sh` is the source of truth).\n"
                f"The port was first made against `{original.group(1)}` — the merge-base where the\n"
            )
            doc.write_text(text[: original.start()] + lead + text[original.end() :])
            print(f"{doc.parent.name}: rewritten")
        elif current is not None and current.group(1) != pin:
            doc.write_text(text[: current.start(1)] + pin + text[current.end(1) :])
            print(f"{doc.parent.name}: pin updated")
        elif original is None and current is None:
            print(f"{doc.parent.name}: NO PIN SENTENCE FOUND")
        else:
            print(f"{doc.parent.name}: current")


if __name__ == "__main__":
    main()
