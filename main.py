#!/usr/bin/env python3
"""make.fun entry: Sum up 6 December's world news in one image.

Writes the pre-built image in this repository to /output/entry.png.
No network, no randomness, no clock: running it twice writes identical bytes.
The image itself was built offline with build_image.py (Pillow + DejaVu fonts)
from news verified on 2026-12-06.
"""
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"
DST = Path("/output/entry.png")

def main():
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)

if __name__ == "__main__":
    main()
