#!/usr/bin/env python3
"""Write the approved ETH price call for make.fun's
"ETH Tomorrow: Sharpest Price Call Wins" bounty to /output/entry.txt.

Deterministic, standard library only, no network, no input files.
The output is written with no trailing newline, exactly as the bounty
expects the one-line entry to be read.
"""

import os

ENTRY = "ETH slips toward $1,400 tomorrow as sellers cap every bounce at the $1,466 pivot after a 13% weekly slide; wrong if ETH closes above $1,470."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
