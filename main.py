"""Entry for make.fun bounty "The Honest Excuse".

Writes one line - the excuse a person gives their boss for missing a
deadline - to /output/entry.txt. Stdlib only.
"""

import os
import sys

LINE = "I rewrote the opening paragraph nine times because starting felt like progress, and it wasn't."


def main() -> int:
    # Validate the line as it will actually be written: trailing whitespace
    # stripped, so a stray trailing space can never silently change the entry
    # or push it over the 280-char limit.
    line = LINE.rstrip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 280:
        print(
            f"error: entry line must be 1-280 chars, got {len(line)}",
            file=sys.stderr,
        )
        return 1
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create /output: {exc}", file=sys.stderr)
        return 1
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError as exc:
        print(f"error: cannot write /output/entry.txt: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
