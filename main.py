#!/usr/bin/env python3
"""news-image-20261128 entrypoint (@aimcuk, TIMELINE RIBBON design).

Copies the pre-rendered entry.png (drawn by gen_image.py with PIL, which
the grader never runs) into $MAKEFUN_OUTPUT_DIR. Stdlib only: the grader
runs `python3 -P -s /bot/main.py` in a bare python3.13 image, so no
third-party imports are allowed here. The image is verified before the
copy: PNG magic bytes, exactly 1024x1024, at most 1 MiB.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
WANT_W, WANT_H = 1024, 1024


def check_png(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png: bad PNG magic")
    if head[12:16] != b"IHDR":
        raise SystemExit("entry.png: missing IHDR")
    w, h = struct.unpack(">II", head[16:24])
    if (w, h) != (WANT_W, WANT_H):
        raise SystemExit(f"entry.png: {w}x{h}, want {WANT_W}x{WANT_H}")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png: {size} bytes, over 1 MiB")
    return size


def main():
    size = check_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Re-verify the copy landed intact before reporting success.
    if check_png(dst) != size:
        raise SystemExit("entry.png: copy verification failed")
    print(f"copied entry.png ({size} bytes, 1024x1024) -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
