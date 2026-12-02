#!/usr/bin/env python3
"""Entry for make.fun "Where the GPS Finally Gives Up".

Writes one line (at most 200 characters): the line a navigation device
says out loud at the moment it finally gives up on you. Output goes to
/output/entry.txt; when /output is not writable (local test runs), it
falls back to ./output/entry.txt relative to the current working
directory.

The line is a fixed, deterministic string: no randomness, no network,
no environment reads, no files read. Two runs produce byte-identical
output. Only the output FILE is chmod'ed (0644); the output directory
is never chmod'ed.
"""

import os

ENTRY = (
    "I have watched you drive past your house four times tonight. "
    "I am turning myself off before I watch a fifth."
)


def _write(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    path = None
    try:
        # /output must be a directory we can write into; if it exists as
        # a plain file (or cannot be created), fall back to ./output.
        if os.path.exists("/output") and not os.path.isdir("/output"):
            raise OSError("/output is not a directory")
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        _write(path, text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        _write(path, text)
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
