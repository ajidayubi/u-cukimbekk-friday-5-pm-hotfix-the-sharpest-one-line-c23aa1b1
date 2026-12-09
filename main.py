"""Write a Friday 5 PM hotfix commit subject to /output/entry.txt.

The subject follows commit convention and names the breakage in
hard words: payments were charging twice, now they charge once.
The wit comes from the hour itself, so Friday can stand down.
"""

import os

LINE = "fix: payments charge once, not twice; Friday can stand down"
MAX_CHARS = 100


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry line must be 1 to 100 characters")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
