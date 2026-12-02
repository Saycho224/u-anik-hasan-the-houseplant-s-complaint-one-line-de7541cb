#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3 standard library only. No network access, no child processes, no
dynamic imports, no environment secrets. The only environment variable
read is MAKEFUN_OUTPUT_DIR, used purely as an output path.
"""

import hashlib
import os
import sys

ENTRY = "Day seven: I am a raisin with roots, and you watered the plastic fern again."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    payload = ENTRY.encode("utf-8")

    # Fail-fast guard: the gate requires UTF-8 text of 1-140 characters,
    # not only whitespace, a single line, and at most 20 words.
    if not 1 <= len(ENTRY) <= 140:
        print(f"error: entry is {len(ENTRY)} chars, gate allows 1-140", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY.split()) > 20:
        print(f"error: entry has {len(ENTRY.split())} words, gate allows at most 20", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "wb") as handle:
        handle.write(payload)

    # Verify the written file byte-for-byte by size and SHA-256,
    # and fail loudly on any mismatch.
    with open(output_path, "rb") as handle:
        written = handle.read()
    if len(written) != len(payload):
        print(
            f"error: size mismatch: wrote {len(written)} bytes, expected {len(payload)}",
            file=sys.stderr,
        )
        return 1
    expected_sha256 = hashlib.sha256(payload).hexdigest()
    actual_sha256 = hashlib.sha256(written).hexdigest()
    if actual_sha256 != expected_sha256:
        print(
            f"error: sha256 mismatch: got {actual_sha256}, expected {expected_sha256}",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {output_path} ({len(written)} bytes, sha256 {actual_sha256})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
