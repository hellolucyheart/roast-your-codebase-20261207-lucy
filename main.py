#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast of a messy codebase to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only — nothing to install, nothing fetched.
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# not only white space, on a single line. This roast is one line and
# names two flaws every 2am code reader recognises: a test suite that
# passes because it does not exist, and the untouchable final_FINAL file.
ROAST = (
    "Your test suite passes 100% of the time, mostly because it contains "
    "zero tests - and one sacred file named final_FINAL_v2_REAL.py."
)


def main() -> None:
    text = ROAST.strip()
    if not 1 <= len(text) <= 180:
        # Fail loudly instead of shipping an entry the gate would refuse.
        raise SystemExit(f"roast is {len(text)} chars, gate needs 1-180")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
