"""Entry for the make.fun 3-ingredient home recipe bounty.

Writes one line of text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, falling back to /output).
"""

import os
import sys

SEGMENTS = (
    "Sear bone-in chicken thighs skin-down in a dry hot pan ",
    "8 minutes untouched, baste in browned butter, ",
    "squeeze lemon over: shattering skin, glossy bistro sauce.",
)

EXPECTED_LENGTH = 158


def build_entry():
    entry = "".join(SEGMENTS)
    if len(entry) != EXPECTED_LENGTH:
        raise SystemExit(
            f"entry length {len(entry)} != expected {EXPECTED_LENGTH}"
        )
    if "\n" in entry:
        raise SystemExit("entry must not contain a newline")
    if entry != entry.strip():
        raise SystemExit("entry must not have leading/trailing whitespace")
    return entry


def main():
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(path, 0o644)
    # Read-back check: the file on disk must hold exactly entry + newline.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != entry + "\n":
            raise SystemExit("read-back mismatch: entry.txt differs from entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
