#!/usr/bin/env python3
"""Reassemble the original FINAL v3 Roblox Studio XML place from GitHub segments."""
from pathlib import Path
import hashlib

BASE = Path(__file__).resolve().parent.parent
SEGMENTS = BASE / "segments" / "final"
TARGET = BASE / "Catch_a_Fish_Map_FINAL_v3.rbxlx"
EXPECTED_SHA256 = "9835dce3fc9f25052d5ea39c7ecea0c7b80385345f604c73311fa2ac1074c655"
EXPECTED_BYTES = 4333811
EXPECTED_PARTS = 70

def main():
    pieces = sorted(SEGMENTS.glob("*.part"))
    if len(pieces) != EXPECTED_PARTS:
        raise RuntimeError(f"Expected {EXPECTED_PARTS} chunks, found {len(pieces)}")
    for i, f in enumerate(pieces):
        if f.name != f"{i:03d}.part":
            raise RuntimeError(f"Unexpected segment at index {i}: {f.name}")
    payload = b"".join(p.read_bytes() for p in pieces)
    actual = hashlib.sha256(payload).hexdigest()
    if len(payload) != EXPECTED_BYTES or actual != EXPECTED_SHA256:
        raise RuntimeError(f"Verification failed: size={len(payload)} sha256={actual}")
    TARGET.write_bytes(payload)
    print(f"VERIFIED: {TARGET.name} ({len(payload)} bytes, sha256 {actual})")

if __name__ == "__main__":
    main()
