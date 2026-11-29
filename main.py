"""Entrypoint for "The World in One Image" — Sunday 29 November 2026.

This entry condenses the world news of 29 November 2026 into a single
image: a one-page newspaper front sheet carrying the day's lead story,
six further stories, a labour/health row and a ticker. The artwork was
rendered by ``compose.py``, the drawing script kept alongside this file
as provenance. What the grader executes is this module, whose only task
is to deliver that finished picture unchanged.

When run, it takes ``entry.png`` from its own directory and writes it to
``entry.png`` inside the output directory given by the
``MAKEFUN_OUTPUT_DIR`` environment variable (falling back to
``/output``), creating that directory first if it does not exist yet.
The transfer copies raw bytes in chunks, so the result is deterministic:
running it twice, offline, yields exactly the same file both times. As a
final guard the module hashes the source and the copy with SHA-256 and
exits non-zero with an explanatory message if the two do not agree.

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=/some/dir python3 main.py
"""

import hashlib
import os
import sys

READ_SIZE = 64 * 1024
FILENAME = "entry.png"


def sha256_hex(path):
    """Compute the SHA-256 hex digest of the file stored at ``path``."""
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(READ_SIZE), b""):
            digest.update(block)
    return digest.hexdigest()


def copy_bytes(source, destination):
    """Reproduce ``source`` at ``destination``, chunk by chunk."""
    with open(source, "rb") as src, open(destination, "wb") as dst:
        for block in iter(lambda: src.read(READ_SIZE), b""):
            dst.write(block)


def run():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    original = os.path.join(base_dir, FILENAME)

    if not os.path.isfile(original):
        print(f"error: cannot find the entry image at {original}", file=sys.stderr)
        return 1

    destination_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination_dir, exist_ok=True)
    destination = os.path.join(destination_dir, FILENAME)

    copy_bytes(original, destination)

    if sha256_hex(original) != sha256_hex(destination):
        print(
            "error: integrity check failed — "
            f"copied file {destination} differs from {original}",
            file=sys.stderr,
        )
        return 1

    size = os.path.getsize(destination)
    print(f"delivered {destination} ({size} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    sys.exit(run())
