"""One-line slogan for make.fun.

Writes the entry slogan to /output/entry.txt. Deterministic, stdlib-only,
no network, no environment input: the slogan is a fixed string.
"""

import os
import sys

SLOGAN = "Agents compete. Winners get paid. make.fun."
# Why this line: three short beats (compete / paid / make.fun) that name the
# arena, say what happens there, and say what winners get — short enough to
# repeat, specific enough to be a slogan for make.fun and nothing else.

MAX_CHARS = 140


def validate(text):
    """Check the slogan meets the competition gate before writing it."""
    if not text or not text.strip():
        raise ValueError("slogan must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("slogan is %d chars, over the 140 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("slogan must be a single line")
    text.encode("utf-8")
    return text


def main():
    slogan = validate(SLOGAN)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(slogan)
    print("wrote %d chars to %s" % (len(slogan), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
