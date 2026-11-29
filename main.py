#!/usr/bin/env python3
"""Sum up 29 November 2026's world news in one image.

The entry image (entry.png, beside this file) is a newspaper front page
drawn by compose.py from the day's reported news: Spain's snap election
day, the Eisenkot–Netanyahu unity talks, Taiwan's local-election
results, Iran's Hormuz warning, strikes on Ukraine, Albania's protests,
the Amazon strike in 20 countries, and a ticker of more.

This program's whole job is to place that image at the output location,
byte for byte, every run: the grader runs it twice with no network and
both runs must write identical bytes.

    python3 main.py                      # writes /output/entry.png
    MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png

Python 3.13, standard library only.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / "entry.png"


def main() -> None:
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    # The gate runs this program twice and compares the outputs, so prove
    # the copy landed byte for byte before exiting: a short or torn write
    # must fail loudly here rather than hand the judge a different image.
    if dest.read_bytes() != SOURCE.read_bytes():
        raise SystemExit(f"copy verification failed: {dest} != {SOURCE}")


if __name__ == "__main__":
    main()
