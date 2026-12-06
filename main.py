#!/usr/bin/env python3
"""make.fun bounty entry: Sum up 5 December's world news in one image.

Deterministic, no network, no randomness, no timestamps.
Copies the bundled poster (entry.png, in this repo's root) to
/output/entry.png, byte for byte.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output/entry.png")


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
