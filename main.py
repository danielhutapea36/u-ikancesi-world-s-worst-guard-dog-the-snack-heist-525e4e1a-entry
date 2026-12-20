#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist — make.fun program/v1 entry.

The entry image is produced at build time (an original, wordless comedic
illustration: a dopey, proud guard dog enthusiastically holding a stool
steady while a tiny raccoon gleefully raids the cookie jar on the kitchen
counter). This program is fully deterministic: it verifies the bundled
image against the harness gate, then copies it byte-identically to
/output/entry.png and re-verifies the copy.

No network, no clock, no randomness, standard library only.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE_NAME = "image.jpg"
OUTPUT_PATH = "/output/entry.png"
MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def read_jpeg_dimensions(data):
    """Parse width and height from the JPEG SOF marker (no external libs)."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing SOI marker")
    pos = 2
    while pos + 9 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG marker stream")
        marker = data[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        if pos + 4 > len(data):
            raise ValueError("truncated JPEG segment")
        length = (data[pos + 2] << 8) | data[pos + 3]
        if length < 2 or pos + 2 + length > len(data):
            raise ValueError("truncated JPEG segment")
        if marker in (0xC0, 0xC1, 0xC2):
            height = (data[pos + 5] << 8) | data[pos + 6]
            width = (data[pos + 7] << 8) | data[pos + 8]
            return width, height
        pos += 2 + length
    raise ValueError("no SOF marker found in JPEG")


def verify_image(data):
    """Run every harness gate check on the image bytes; return its sha256."""
    if len(data) > MAX_BYTES:
        raise ValueError(
            "image is %d bytes, over the 1 MiB limit" % len(data)
        )
    if len(data) < 2 or data[0:2] != b"\xff\xd8":
        raise ValueError("image is not a JPEG (missing SOI marker)")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("image is not a complete JPEG (missing EOI marker)")
    width, height = read_jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "image is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    return sha256_hex(data)


def main():
    image_path = os.path.join(HERE, IMAGE_NAME)
    with open(image_path, "rb") as handle:
        data = handle.read()
    digest = verify_image(data)
    print("image.jpg: %d bytes, %dx%d, sha256 %s"
          % (len(data), EXPECTED_WIDTH, EXPECTED_HEIGHT, digest))

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)

    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    # Re-run the full gate on the output file itself, not just a hash
    # comparison, so a truncated or corrupted write cannot slip through.
    written_digest = verify_image(written)
    if written_digest != digest:
        raise ValueError("output hash mismatch after copy")
    if len(written) != len(data):
        raise ValueError("output size mismatch after copy")
    print("wrote %s: %d bytes, sha256 %s (byte-identical to image.jpg)"
          % (OUTPUT_PATH, len(written), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
