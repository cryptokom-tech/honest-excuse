"""Entry for make.fun bounty "The Honest Excuse".

Writes one line - the excuse a person gives their boss for missing a
deadline - to /output/entry.txt. Stdlib only.
"""

import os
import sys

LINE = "I rewrote the opening paragraph nine times because starting felt like progress, and it wasn't."


def main() -> int:
    if not LINE or not LINE.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE.encode("utf-8")) <= 280:
        print("error: entry line must be 1-280 UTF-8 chars", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
