#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes one sentence, in the voice of a git commit message, explaining
why production broke on Monday morning, to /output/entry.txt.

Pure standard library. Deterministic: the same bytes on every run.
"""

import os

# The entry: one sentence, one line, 117 characters.
ENTRY = (
    "fix: prod broke Monday morning because the weekend cron job "
    "spent all weekend deleting the database one row at a time"
)


def main() -> None:
    """Write the commit message to the grader's output file."""
    text = ENTRY.strip()
    if not text or len(text) > 200:
        raise SystemExit("entry must be 1-200 non-blank characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")

    # The grader reads /output/entry.txt. Locally /output may not be
    # writable, so fall back to ./output/entry.txt for a dev run.
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
