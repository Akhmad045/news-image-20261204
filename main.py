#!/usr/bin/env python3
"""news-image-20261204: place the pre-rendered front page at /output/entry.png.

The picture itself is drawn by draw.py and shipped in this repository as
entry.png; this entrypoint only copies it into the output directory and
checks it is a well-formed 1024x1024 PNG under 1 MiB whose bytes match the
hash recorded below. Standard library only, no network, no randomness.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import sys
from pathlib import Path

EXPECTED_HASH = "c5de71bbcba9043d85f6de04e277cb8c2642200430bd3ec1b1014e26abc85c4f"
MAX_SIZE = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def source_path() -> Path:
    return Path(__file__).resolve().parent / "entry.png"


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def dimensions(blob: bytes) -> tuple[int, int]:
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    return width, height


def run() -> int:
    src = source_path()
    dst = destination()
    shutil.copyfile(src, dst)
    blob = dst.read_bytes()
    if blob[:8] != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a PNG file")
    if len(blob) > MAX_SIZE:
        raise SystemExit("entry.png is larger than 1 MiB")
    width, height = dimensions(blob)
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png is %dx%d, expected 1024x1024" % (width, height))
    digest = hashlib.sha256(blob).hexdigest()
    if digest != EXPECTED_HASH:
        raise SystemExit("entry.png sha256 mismatch: %s" % digest)
    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (dst, len(blob), width, height, digest))
    return 0


if __name__ == "__main__":
    sys.exit(run())
