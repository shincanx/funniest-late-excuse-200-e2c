"""Funniest one-line excuse for being late (make.fun entry).

Writes the excuse to entry.txt inside $MAKEFUN_OUTPUT_DIR.
"""

import os

EXCUSE = (
    "A goose held a meeting in my driveway, and nobody had "
    "the authority to adjourn it."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"excuse must be 1-200 characters, got {len(EXCUSE)}")
    if "\n" in EXCUSE:
        raise ValueError("excuse must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as fh:
        written = fh.read().strip()
    if written != EXCUSE:
        raise RuntimeError("entry.txt round-trip check failed")
    print(EXCUSE)
    print(f"{len(EXCUSE)} characters")


if __name__ == "__main__":
    main()
