"""One-line entry for the make.fun bounty "One Line, No Mercy: Roast Your Codebase" — up to 180 characters.

A 2am tour of the repo turns up a function named fixLater(), written in
2019, still holding up the entire checkout flow — the load-bearing wall
nobody dares to touch.
"""

import os

MAX_CHARS = 180
ENTRY_LINE = "I opened this repo at 2am and found a function named fixLater() written in 2019 — it is still the load-bearing wall of the entire checkout flow."


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)
    print(f"wrote {len(ENTRY_LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    emit_entry()
