#!/usr/bin/env python3
"""news-image-20261204 entry: writes the 4 December 2026 world-news front
page to /output/entry.png.

Deterministic: the image is pre-rendered by draw.py (PIL, no randomness,
no network, no timestamps) and shipped as entry.png in this repo; this
program only copies it to the output directory and validates it.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

EXPECTED_SHA256 = "94c632f7af41727b1a03e6e32738665e279c3d73e0e64651a27ffd38ef94ea7b"
MAX_BYTES = 1_048_576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)

    with open(dst, "rb") as f:
        data = f.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    assert len(data) <= MAX_BYTES, "entry.png exceeds 1 MiB"
    w = int.from_bytes(data[16:20], "big")
    h = int.from_bytes(data[20:24], "big")
    assert (w, h) == (1024, 1024), "expected 1024x1024, got %dx%d" % (w, h)
    sha = hashlib.sha256(data).hexdigest()
    assert sha == EXPECTED_SHA256, "sha256 mismatch: %s" % sha
    print("entry.png: %d bytes, %dx%d, sha256 %s" % (len(data), w, h, sha))
    return 0


if __name__ == "__main__":
    sys.exit(main())
