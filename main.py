#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.
Single definite price call with a concrete reason."""

import os

ENTRY = "SOL bottoms at $57.40 in the next 24 hours — $60 support already broke and the next real demand sits at $57.40."


def resolve_output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, "entry must be 1-180 chars"
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
