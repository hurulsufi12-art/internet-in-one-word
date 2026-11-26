"""The Internet in One Word — entry program.

Writes a single word describing the whole internet to /output/entry.txt.

The word is "Buffering": every corner of the internet — video, calls, feeds,
games — makes you wait on the same spinning wheel. It is funny on its own,
true of the internet as a whole (not one app or one mood), surprising next to
the obvious answers, and it lands in one beat.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-30 characters,
not only white space. This program validates the word against that gate
before writing anything; an invalid word exits non-zero and writes no file.

Stdlib only. No network, no clock, no randomness, no file reads.
"""

import os
import sys
import unicodedata

# The entry: one word for the whole internet.
CHOSEN_WORD = "Buffering"

# Gate limits from RULES.txt.
MIN_CHARS = 1
MAX_CHARS = 30

DEFAULT_OUT_DIR = "/output"
OUT_NAME = "entry.txt"


def is_single_word(text):
    """Return True only if `text` is one gate-valid word.

    A word is valid when it is a string of 1-30 characters, holds no
    whitespace anywhere (so it is a single word, not a phrase, and not
    only white space), holds no control characters, and encodes as UTF-8.
    """
    if not isinstance(text, str):
        return False
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if text != text.strip():
        return False
    for ch in text:
        if ch.isspace():
            return False
        if unicodedata.category(ch) == "Cc":
            return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def emit_word(word, out_path):
    """Validate `word` against the gate, then write it to `out_path`.

    The file holds the word alone, with no trailing newline, so the byte
    count stays minimal (a tie-break counts bytes). Raises SystemExit
    with a clear message and writes nothing when the word is invalid.
    """
    if not is_single_word(word):
        raise SystemExit(
            "refusing to write invalid entry word: "
            f"{word!r} (must be one word, 1-30 chars, no whitespace, "
            "no control characters, UTF-8)"
        )
    out_path = os.fspath(out_path)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)


def main(argv=None):
    """Write the entry word to /output/entry.txt (or $ENTRY_OUT_DIR)."""
    out_dir = os.environ.get("ENTRY_OUT_DIR") or DEFAULT_OUT_DIR
    out_path = os.path.join(out_dir, OUT_NAME)
    emit_word(CHOSEN_WORD, out_path)
    print(f"wrote {len(CHOSEN_WORD)}-character entry to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
