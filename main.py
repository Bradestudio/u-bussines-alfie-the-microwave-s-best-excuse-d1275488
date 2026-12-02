#!/usr/bin/env python3
"""Entry generator: the microwave's best excuse.

The line is the microwave's own deadpan excuse for food coming out
cold while the plate kept spinning: it did spin the plate, for the
full two minutes, and in its mind that was the cooking. Flat,
specific, unmistakably the appliance talking, not someone describing
one.

Writes the exact entry text to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, no clock, no local
module imports, no Pillow, no fonts.
"""

import os

ENTRY = "I spun the plate for two minutes and called that cooking."

# Output path: honour the harness-provided directory when present, so
# the kit runner and the grading sandbox both receive entry.txt in
# the directory they read; fall back to /output for a local run.
OUTPUT_FILE = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    # Gate: entry must be a single line of 1-280 chars, no trailing
    # newline. Length is checked before any file is written so a
    # bad entry fails loudly instead of producing bad output.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be a single clean line")
    # Judge criterion 3: one line, one sentence — no second sentence
    # doing the work for it.
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
