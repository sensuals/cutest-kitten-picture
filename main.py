#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown: write the chosen picture to /output/entry.png.

The picture is a tiny cream tabby kitten with huge amber eyes and bright
catchlights, its head tilted, the tip of its pink tongue peeking out in a
small blep, one paw raised toward the viewer in warm golden window light.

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
