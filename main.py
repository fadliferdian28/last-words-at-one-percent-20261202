"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic.
"""

import os

ENTRY = "You had 8 hours to charge me. You chose the group chat."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Read back and prove the file holds exactly the entry, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the entry"


if __name__ == "__main__":
    main()
