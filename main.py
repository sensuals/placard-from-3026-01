#!/usr/bin/env python3
"""Write the Placard from 3026 entry sentence to entry.txt.

The entry is one museum wall-card sentence about a 2026 wireless
internet router. Standard library only, no network, deterministic:
the sentence is a literal and every run writes the same bytes.
"""

import os

LINE = (
    "This wireless internet router, a small box with blinking green "
    "lights, supplied the household's connection to distant computers "
    "and was repaired, whatever the fault, by unplugging it, waiting "
    "ten seconds, and plugging it in again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
