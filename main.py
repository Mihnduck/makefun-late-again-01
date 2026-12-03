"""Late Again: Funniest One-Line Excuse — entry program.

Writes our original one-line excuse for turning up late to work to
/output/entry.txt.

The excuse was written to the brief: a single line, under 160
characters, that reads like a real excuse someone would give a boss,
lands its laugh on its own, and finds a premise the rest of the field
will not be using (a calendar invite from yourself that you were too
polite to decline — not another alarm, snooze button, traffic jam,
smart lock, lift or satnav).

Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
a single line, not only white space. The excuse is 122 characters,
25 words, one line, plain text. It is written with no trailing
newline, so the file is exactly 122 bytes.
"""

import os
import sys

EXCUSE = "My calendar booked me into a meeting with myself at 8 a.m., and I couldn't find a polite way to decline, so I attended it."
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the brief's gate before writing anything."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> int:
    validate(EXCUSE)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, OUTPUT_NAME)

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(EXCUSE)

    size = os.path.getsize(dst)
    if size != len(EXCUSE.encode("utf-8")):
        print(f"error: wrote {size} bytes, expected {len(EXCUSE)}", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
