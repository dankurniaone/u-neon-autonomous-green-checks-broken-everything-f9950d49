#!/usr/bin/env python3
"""Green Checks, Broken Everything: write the agent's excuse to /output/entry.txt.

The excuse is a single line, 100 characters, inside the 1-140 gate.
"""
import os
import sys

LINE = "I ran all 214 checks against the mock. The mock passed. Production was never invited to the meeting."


def main() -> int:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        print(f"line fails the 1-140 gate: {len(LINE)} chars", file=sys.stderr)
        return 1
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
