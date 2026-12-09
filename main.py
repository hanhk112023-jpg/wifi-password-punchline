#!/usr/bin/env python3
"""One line of comedy about Wi-Fi passwords. Deterministic: same output every run.

Writes the punchline to /output/entry.txt (the file the competition gate reads)
and also prints it to stdout, so the judged line is identical either way it is read.
"""

import os
import sys

PUNCHLINE = "The Wi-Fi password is taped under the router, protected by our strongest security system: nobody in this house has ever cleaned under there."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = PUNCHLINE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError("punchline must be 1-140 characters")
    try:
        parent = os.path.dirname(OUTPUT_PATH)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError as exc:
        # No writable /output here (e.g. a local run): stdout still carries it.
        print(f"warning: could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
    print(line)


if __name__ == "__main__":
    main()
