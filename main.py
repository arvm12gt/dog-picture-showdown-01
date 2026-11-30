#!/usr/bin/env python3
"""Cutest Dog Picture Showdown.

Writes our own AI-generated cute dog portrait to /output/entry.png.
The picture is stored byte-for-byte in puppy.jpg (a 1024x1024 JPEG,
133,333 bytes, inside the competition's gate of at most 1,048,576 bytes
and 1024x1024 pixels); this program copies it unchanged to the output
path, so two runs produce byte-identical files. No network, no
randomness, no timestamps in the output.
"""

import os
import struct


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) of a JPEG, parsed from its SOF marker."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing SOI marker")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing EOI marker")
    pos = 2
    while pos + 9 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG marker stream")
        marker = data[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        seg_len = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(
                ">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + seg_len
    raise ValueError("no SOF marker found in JPEG")

ASSET_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "puppy.jpg")

MAX_BYTES = 1_048_576  # gate: at most 1 MiB
MAX_DIMENSION = 1024   # gate: at most 1024 by 1024 pixels

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_NAME = "entry.png"


def main() -> None:
    with open(ASSET_PATH, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"picture is {len(data)} bytes, over the "
            f"{MAX_BYTES} byte gate"
        )
    width, height = jpeg_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            f"picture is {width}x{height}, over the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} gate"
        )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(out_path, "wb") as f:
        f.write(data)
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("output does not match the picture byte-for-byte")
    out_w, out_h = jpeg_dimensions(written)
    if (out_w, out_h) != (width, height):
        raise ValueError("output dimensions changed during the write")


if __name__ == "__main__":
    main()
