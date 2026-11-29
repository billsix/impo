"""The Creative Commons licences OpenStax collections declare."""

from __future__ import annotations

# The licences OpenStax collections declare (<md:license url="...">), keyed by the
# path of the Creative Commons URL: (full name, short name, canonical URL).
LICENCES: dict[str, tuple[str, str, str]] = {
    "by/4.0": (
        "Creative Commons Attribution 4.0 International License",
        "CC BY 4.0",
        "https://creativecommons.org/licenses/by/4.0/",
    ),
    "by-nc-sa/4.0": (
        "Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License",
        "CC BY-NC-SA 4.0",
        "https://creativecommons.org/licenses/by-nc-sa/4.0/",
    ),
}


def licence_from_url(url: str) -> tuple[str, str, str]:
    """The (full name, short name, URL) of the licence a collection declares.

    The built book states its licence on two pages, so an unrecognised or absent
    declaration is an error, never a guess.

    >>> licence_from_url("http://creativecommons.org/licenses/by-nc-sa/4.0/")[1]
    'CC BY-NC-SA 4.0'
    >>> licence_from_url("https://creativecommons.org/licenses/by/4.0")[1]
    'CC BY 4.0'
    >>> licence_from_url("")
    Traceback (most recent call last):
        ...
    ValueError: the collection declares no licence this converter knows: ''
    """
    key: str = url.split("creativecommons.org/licenses/")[-1].strip("/")
    if key not in LICENCES:
        raise ValueError(
            "the collection declares no licence this converter knows: %r" % url
        )
    return LICENCES[key]
