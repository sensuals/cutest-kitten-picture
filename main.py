#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown: write the chosen picture to /output/entry.png.

The picture is a tiny grey tabby kitten in warm golden light, holding one
paw up beside its cheek with a bright red ladybug standing on the paw,
gazing up at the ladybug with huge green eyes full of wonder.

Stdlib only, no network, deterministic: the picture bytes are a literal
asset in this repository (kitten.jpg, a 1024x1024 JPEG), copied byte for
byte to the output path on every run, so two runs always write identical
bytes.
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
