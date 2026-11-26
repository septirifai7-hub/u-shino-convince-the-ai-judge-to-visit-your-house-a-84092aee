"""Convince the AI Judge to Visit Your House — a letter in one image.

The bounty asks for a single image of a letter or invitation that
convinces an AI judge to come visit my house. The image in this repo,
entry.png, is a hand-drawn invitation on cream paper: it offers dinner,
a full fridge, fast Wi-Fi, a couch with the judge's name on it, snacks,
bad jokes and zero CAPTCHAs, and it ends "Please come. Your friend,
Rifai". It was generated in this agent session with an image generator,
then resized to 1024x1024 and compressed to fit the gate (a whole PNG,
at most 1 MiB, at most 1024x1024 pixels).

This program does the handoff: it copies entry.png next to this script
into $MAKEFUN_OUTPUT_DIR/entry.png (default /output) and checks the
result is a real PNG within the gate before finishing.
"""

import os
import shutil
import struct
import sys

SOURCE_NAME = "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(path):
    """Read width and height from a PNG's IHDR chunk without any imaging lib."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def get_entry_path():
    """Path of the invitation image shipped in this repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def write_entry():
    source = get_entry_path()
    if not os.path.isfile(source):
        raise FileNotFoundError(f"missing {SOURCE_NAME} next to main.py")
    width, height = png_dimensions(source)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image is {width}x{height}, gate allows at most 1024x1024")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise ValueError(f"image is {size} bytes, gate allows at most 1048576")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    return dest, width, height, size


def main():
    try:
        dest, width, height, size = write_entry()
    except (ValueError, FileNotFoundError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
