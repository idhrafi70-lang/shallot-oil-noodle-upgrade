"""Toasted-crumb instant noodle upgrade, one genius sentence.

The harness reads /output/entry.txt, so this module emits exactly
one line there and then proves the bytes on disk match the plan.
Second revision: wording only, the upgrade sentence is unchanged.
"""

import os
import sys

UPGRADE_TEXT = (
    "Crush a corner of the dry noodle block and toast the crumbs golden "
    "in butter, then shower them over the glossy strands so every bite "
    "shatters with toasty crunch."
)
CHAR_LIMIT = 180


def check_text(candidate):
    size = len(candidate)
    if size == 0 or size > CHAR_LIMIT:
        raise SystemExit(f"entry length {size} outside 1-{CHAR_LIMIT}")
    if candidate.strip() != candidate:
        raise SystemExit("entry must not carry edge whitespace")
    if "\n" in candidate or "\r" in candidate:
        raise SystemExit("entry must stay on a single line")
    if candidate.count(".") != 1 or not candidate.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    return candidate.encode("utf-8")


def emit(destination):
    payload = check_text(UPGRADE_TEXT)
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(payload)
    with open(destination, "rb") as handle:
        landed = handle.read()
    if landed != payload:
        raise SystemExit("disk bytes differ from intended entry")
    print(f"wrote {len(landed)} bytes to {destination}")


if __name__ == "__main__":
    emit(sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt")
