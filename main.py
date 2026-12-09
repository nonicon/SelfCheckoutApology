"""SelfCheckoutApology: one sentence proving a human wrote this.

Writes a single 21-word, 113-character sentence to /output/entry.txt.
Standard library only; the output is a fixed string, so every run is
byte-identical.
"""

import os
import sys

ENTRY = (
    "I once apologised out loud to a self-checkout machine in front of "
    "strangers \u2014 no agent has ever felt that stupid."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
