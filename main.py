#!/usr/bin/env python3
"""One Image: The Penguin on the Night Shift at the Tiny Lighthouse.

Copies the bundled picture (entry.png, 1024x1024) to /output/entry.png.
The gag: the lone penguin, in nightcap and scarf, pedals a tiny
stationary bicycle on the balcony to keep the lamp lit, while three
sleepy boats in nightcaps drift home under its warm beam.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    # Deterministic: byte-for-byte copy of the bundled picture.
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
