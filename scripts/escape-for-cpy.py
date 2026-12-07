#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 René Kijewski <pypi.org@k6i.de>
# SPDX-License-Identifier: ISC

"""
Convert a text input to a C + Python compatible, escaped string.
Reads STDIN and writes to STDOUT.
"""

import sys

ESCAPES = {
    "\0": r"\0",
    "\t": r"\t",
    "\r": r"\r",
    "\x1b": r"\x1b",
    '"': r"\"",
    "\\": r"\\",
    "\x7f": r"\x7f",
}


def escape_line(line: str) -> str:
    return "".join(ESCAPES.get(character, character) for character in line)


def main() -> None:
    source = iter(sys.stdin.buffer.readline, b"")
    line = next(source, None)

    sys.stdout.buffer.write(b'"""\\\n')
    while line is not None:
        following_line = next(source, None)
        has_following_line = following_line is not None

        if line.endswith(b"\n"):
            line = line[:-1]
            if line.endswith(b"\r"):
                line = line[:-1]

        escaped = escape_line(line.decode("utf-8")).encode("utf-8")
        sys.stdout.buffer.write(escaped)
        sys.stdout.buffer.write(b"\\n\\\n" if has_following_line else b"\\\n")
        line = following_line

    sys.stdout.buffer.write(b'"""\n')


if __name__ == "__main__":
    main()
