"""One-Line Language Roast — make.fun entry.

Writes the chosen roast (a single line, at most 160 characters) to
/output/entry.txt. The entry roasts Go's famously repetitive error
handling: real Go programs really do repeat `if err != nil` after
nearly every call, so the joke lands on something every Go
programmer recognises on sight.
"""

from __future__ import annotations

import os
import stat

# The chosen entry: variant B (Go). 112 characters, one line.
ENTRY = (
    "Go's error handling is just 'if err != nil' copy-pasted so many "
    "times your program is 10% logic and 90% apology."
)

MAX_LENGTH = 160
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    """Enforce the competition gate: 1-160 chars, one line, UTF-8."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_LENGTH} limit"
        )
    text.encode("utf-8")  # raises if not encodable UTF-8


def main() -> None:
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read back and re-validate so a partial write can never pass silently.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")
    validate(written)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
