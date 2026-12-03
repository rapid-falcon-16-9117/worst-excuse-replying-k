"""Write the contest entry line to the output directory.

Reads the output directory from $MAKEFUN_OUTPUT_DIR (falling back to
/output) and writes entry.txt containing the final one-line excuse.
"""

import os
import sys

LINE = (
    "My dad's last text was three paragraphs about his chemo; "
    "I was 19 and replied 'k' \u2014 six years later, the draft folder "
    "still calls it unfinished."
)


def main() -> int:
    line = LINE.rstrip()
    if not line:
        print("entry line must not be blank", file=sys.stderr)
        return 1
    if len(line) < 1 or len(line) > 280:
        print(f"entry line is {len(line)} chars, outside the 1-280 range",
              file=sys.stderr)
        return 1
    if len(line) < 90 or len(line) > 160:
        print(f"warning: entry line is {len(line)} chars, outside the "
              "90-160 sweet spot", file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
