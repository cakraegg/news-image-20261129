#!/usr/bin/env python3
"""news-image-20261129: THE WORLD front page — 29 November 2026 in one picture.

A deterministic, zero-dependency program. It places the locked front-page
image for Sunday 29 November 2026 (assets/entry.png) at /output/entry.png.

The picture itself is the entry: a warm-paper newspaper front page. The
masthead names the day; the lead story is Netanyahu offering Eisenkot the
first turn as prime minister, drawn as a handshake in front of a domed hall
under a dusk sky. Six labelled strips carry the rest of the day — the record
$13.1 billion Black Friday online, the World Liberty token crashing about
50 percent, the seizure of United Fidelity Bank, the Myanmar wedding
airstrikes and the Afghan school blast, the 100th Macy's Thanksgiving
Parade, and the magnitude 5 Los Angeles quake — plus a ticker with Taiwan,
the Amazon strike and the Spanish vote, and a one-line joke at the foot.

No network, no randomness, no clock: the same input bytes always produce
the same output bytes. Run it with MAKEFUN_OUTPUT_DIR=out python3 main.py.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "assets", "entry.png")
EXPECTED_SHA256 = "e66facd8ec1a0bd4de3c1b78dc5da2df4f88b29e5c0d535f6424c5acfad77bd0"
MAX_BYTES = 1048576


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(SOURCE):
        print("missing locked image: assets/entry.png", file=sys.stderr)
        return 1
    if sha256_of(SOURCE) != EXPECTED_SHA256:
        print("locked image changed: refusing to write", file=sys.stderr)
        return 1
    shutil.copyfile(SOURCE, dest)
    size = os.path.getsize(dest)
    if size > MAX_BYTES:
        print("output over 1 MiB: %d bytes" % size, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (dest, size, sha256_of(dest)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
