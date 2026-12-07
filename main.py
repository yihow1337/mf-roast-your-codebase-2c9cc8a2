#!/usr/bin/env python3
"""Write the one-line roast to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The text is a constant, so every run emits identical bytes: no newline, no
trailing space, nothing but the line itself.
"""

import os
import sys

ROAST = (
    'Every handler in my side project returns 200 OK with {"ok": false} in the body, '
    "which makes my uptime monitor the most confident liar I've ever shipped."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ROAST)
    print("%d chars -> %s" % (len(ROAST), path), file=sys.stderr)


if __name__ == "__main__":
    main()
