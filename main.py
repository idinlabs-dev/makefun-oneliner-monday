#!/usr/bin/env python3
"""Monday, Reviewed in One Line — make.fun entry.

Writes one single-line review of the author's own Monday to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Gate (from the competition rules): the file must be UTF-8 text of
1 to 200 characters, not only whitespace, a single line, no title,
no explanation. This program is fully deterministic: same line,
same bytes, every run. No network, no randomness, stdlib only.
"""

import os
import sys

# The line. One review, three escalating Monday disasters, punchline last.
LINE = (
    "Monday: one star. My coffee machine broke, the Wi-Fi died mid-call, "
    "and my boss asked for 'a quick minute' at 4:59 p.m."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.strip(), "entry must not be only whitespace"

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Real summary log to stderr: what was written and the gate check.
    print(
        f"wrote {path}: {len(text)} chars, 1 line, "
        f"{len(text.encode('utf-8'))} bytes, gate 1-200 OK",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
