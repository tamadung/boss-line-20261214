"""Write the one-line entry for the make.fun boss-line bounty.

The entry is a single line (at most 200 characters) addressed to a boss,
naming one exact moment: being called "a family here" while leave for an
actual family funeral is denied. The program writes it to
/output/entry.txt and validates the byte round-trip before exiting.
"""

import os
import sys

LINE = (
    "You called us 'a family here' while denying my leave for my actual "
    "family's funeral - so which family should I send the flowers to?"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= 200:
        print(f"entry length {len(LINE)} outside 1..200", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("entry must be one non-blank line", file=sys.stderr)
        return 1

    payload = LINE.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)

    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != payload:
        print("byte round-trip mismatch", file=sys.stderr)
        return 1
    if written.decode("utf-8") != LINE:
        print("utf-8 round-trip mismatch", file=sys.stderr)
        return 1

    print(LINE)
    print(f"wrote {len(payload)} bytes ({len(LINE)} chars) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
