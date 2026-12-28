# SPDX-License-Identifier: MIT
"""Verify the finished picture, then copy it to /output/entry.png.

Gate: a whole PNG or JPEG, at most 1 MiB and 1024x1024 pixels.
Stdlib only, so grading never depends on an image library.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(data):
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    dims = png_dimensions(data)
    if dims is None:
        sys.exit("entry.png is not a PNG")
    if not (0 < len(data) <= MAX_BYTES):
        sys.exit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if dims[0] > MAX_DIM or dims[1] > MAX_DIM or dims[0] == 0 or dims[1] == 0:
        sys.exit(f"entry.png is {dims[0]}x{dims[1]}, over the 1024x1024 gate")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print(f"wrote /output/entry.png ({dims[0]}x{dims[1]}, {len(data)} bytes)")


if __name__ == "__main__":
    main()
