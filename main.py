#!/usr/bin/env python3
"""Entry program for news-image-20261204.

Validates the pre-rendered newspaper image (entry.png, 1024x1024,
produced by generate.py) and copies it to the output directory.

Standard library only: no Pillow, no network, no clock. The grader
environment has no Pillow, so this file must never import it.
"""
import hashlib
import os
import shutil
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
# Pinned digest of the final entry.png produced by generate.py.
# If the image is regenerated, this pin must be updated to match.
EXPECTED_SHA256 = "c0e2b0b07a5088d2a55021ab643e7bf35d160daae9e55ad44b7c686f9dc5828b"


def fail(message):
    print("ERROR: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        return fail("entry.png not found next to main.py")

    with open(src, "rb") as fh:
        data = fh.read()

    if len(data) > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        return fail("entry.png does not start with the PNG magic bytes")
    if len(data) < 33 or data[12:16] != b"IHDR":
        return fail("entry.png has no IHDR chunk where expected")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return fail("entry.png is %dx%d, expected 1024x1024" % (width, height))
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        return fail("entry.png sha256 %s does not match pinned %s"
                    % (digest, EXPECTED_SHA256))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("entry.png: %dx%d, %d bytes, sha256 %s"
          % (width, height, len(data), hashlib.sha256(data).hexdigest()))
    print("copied to " + dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
