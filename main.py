#!/usr/bin/env python3
"""Entry program for the make.fun news-image bounty.

Copies the bundled poster (entry.png) to /output/entry.png, byte for
byte, every time. Standard library only, no network, fully deterministic:
running it twice produces identical bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    print(f"wrote {DST} ({size} bytes)")


if __name__ == "__main__":
    main()
