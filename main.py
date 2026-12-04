#!/usr/bin/env python3
"""news-image-20261204: deliver the pre-drawn front page to the output.

The picture is painted by draw.py and shipped here as entry.png; this
entrypoint only places a copy at the output path and proves it is the
exact file the repository holds: a 1024x1024 PNG under 1 MiB whose sha256
matches the value recorded below. Standard library only, no network,
no randomness, no clock.
"""

import os
import shutil
import sys
from hashlib import sha256
from pathlib import Path

EXPECTED = "02346cf44701fbf5da1935f6fb0935638d03b7a6beebec0df0c545af80110c1a"
LIMIT = 1_048_576
MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    raise SystemExit("entry check failed: " + message)


def here():
    return Path(__file__).resolve().parent


def out_file():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def read_and_check(path):
    data = path.read_bytes()
    if data[:8] != MAGIC:
        fail("not a PNG file")
    if len(data) > LIMIT:
        fail("larger than 1 MiB")
    wide = int.from_bytes(data[16:20], "big")
    high = int.from_bytes(data[20:24], "big")
    if (wide, high) != (1024, 1024):
        fail("dimensions are %dx%d, expected 1024x1024" % (wide, high))
    if sha256(data).hexdigest() != EXPECTED:
        fail("sha256 does not match the recorded value")
    return len(data), wide, high


def main():
    src = here() / "entry.png"
    dst = out_file()
    shutil.copyfile(src, dst)
    size, wide, high = read_and_check(dst)
    print("entry.png OK: %s, %d bytes, %dx%d, sha256 verified %s"
          % (dst, size, wide, high, EXPECTED))
    return 0


if __name__ == "__main__":
    sys.exit(main())
