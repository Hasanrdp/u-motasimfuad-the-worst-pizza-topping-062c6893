#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry.

Writes one funny line pitching a terrible pizza topping to
/output/entry.txt. The topping is yesterday's dishwater, baked into the
crust; the joke turns on the second half, where one bite makes your
tongue file for divorce — the topping is so bad it ends a marriage
between you and your own mouth. One line, 114 characters, no trailing
newline, deterministic: the same bytes on every run.
"""

import hashlib
import os
import sys

LINE = "Our new topping is yesterday\u2019s dishwater, baked right into the crust \u2014 one bite and your tongue files for divorce."

EXPECTED_SHA256 = "b393c3bd76de6c4f93707f08f55817df468420f62590c023e542dc98ddf8e340"
EXPECTED_CHARS = 114
EXPECTED_BYTES = 118

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def gate_ok(line: str) -> bool:
    """The competition gate: 1-200 UTF-8 characters, not only white space."""
    if not (GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS):
        return False
    if not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    return True


def encode(line: str) -> bytes:
    """Pin the line to its hash and size before anything is written."""
    data = line.encode("utf-8")
    if len(line) != EXPECTED_CHARS:
        raise SystemExit(f"line is {len(line)} chars, expected {EXPECTED_CHARS}")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"line is {len(data)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"line sha256 {digest} != expected {EXPECTED_SHA256}")
    if not gate_ok(line):
        raise SystemExit("line fails the competition gate")
    return data


def main() -> None:
    data = encode(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    sys.stdout.write(f"wrote {len(data)} bytes to {path}\n")


if __name__ == "__main__":
    main()
