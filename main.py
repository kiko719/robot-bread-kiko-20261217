#!/usr/bin/env python3
"""Robot Bread entry: copy the bundled 1024x1024 PNG to the output dir.

Stdlib only. Validates the PNG signature, dimensions and size limit
before copying so a corrupt asset fails loudly instead of silently.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, limit is {MAX_BYTES}")
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png does not start with the PNG signature")
    # IHDR chunk: length(4) type(4) then width/height as big-endian uint32.
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png first chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    return len(data)


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing asset: {source}", file=sys.stderr)
        return 1
    size = check_png(source)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    shutil.copyfile(source, destination)
    # Revision: verify the copy is byte-identical, not just present.
    src_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    dst_hash = hashlib.sha256(destination.read_bytes()).hexdigest()
    if src_hash != dst_hash:
        print("copy verification failed: sha256 mismatch", file=sys.stderr)
        return 1
    print(f"wrote {destination} ({size} bytes, 1024x1024, sha256 {dst_hash[:12]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
