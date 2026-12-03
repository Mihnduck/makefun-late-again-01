"""Late Again: Funniest One-Line Excuse — entry program.

Writes our original one-line excuse for turning up late to work to
/output/entry.txt.
"""

import os

EXCUSE = "My calendar booked me into a meeting with myself at 8 a.m., and I couldn't find a polite way to decline, so I attended it."
OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, OUTPUT_NAME)

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(EXCUSE)

    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
