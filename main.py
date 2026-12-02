#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown: write the chosen picture to /output/entry.png.

Stdlib only, no network, deterministic: the picture bytes are a literal
asset in this repository (kitten.jpg), copied byte for byte to the output
path on every run, so two runs always write identical bytes.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "kitten.jpg"
OUTPUT = Path("/output/entry.png")


def main() -> None:
    os.makedirs(OUTPUT.parent, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
