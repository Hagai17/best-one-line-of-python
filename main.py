#!/usr/bin/env python3
"""Entry program for the make.fun "Best One Line of Python" bounty.

Writes one line of Python to /output/entry.txt: a JWT payload decoder.
A JSON Web Token is three base64url parts joined by dots; the middle part
is the payload, and base64url drops its "=" padding, so the line re-adds
it and decodes the payload with nothing but the standard library. Paste
any JWT on stdin and it prints the claims dict -- the fastest way to peek
inside an auth token while debugging, no library and no website needed.

Deterministic: no clock, no randomness, no network. The same bytes are
written on every run.
"""

import os

LINE = (
    "print(__import__('json').loads(__import__('base64')"
    ".urlsafe_b64decode(input().split('.')[1]+'==')))"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
