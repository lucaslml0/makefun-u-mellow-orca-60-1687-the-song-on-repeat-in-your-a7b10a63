"""The song on repeat in my headphones the longest.

Bon Iver's 'Holocene' is the one I looped for a whole winter. The
moment that keeps pulling me back is the breath right before
'and at once I knew' at 2:47 -- the song seems to gather itself,
then let go. On the bus home, windows fogging over, that breath
was the signal to hit replay instead of letting the next track start.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200

ENTRY = (
    "Bon Iver's 'Holocene' — that breath before 'and at once I knew' "
    "at 2:47, looped on a winter bus home until the windows fogged."
)


def validated_entry():
    """Return ENTRY after checking the one-line entry constraints."""
    entry = ENTRY.strip()
    if not entry:
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(entry)}"
        )
    return entry


def write_entry(path=OUTPUT_PATH):
    """Write the validated entry as UTF-8, one line, no trailing newline."""
    entry = validated_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # newline="" keeps the file byte-exact: no newline translation,
    # and we deliberately write no trailing newline after the line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return entry


def main():
    write_entry()


if __name__ == "__main__":
    main()
