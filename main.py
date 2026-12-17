#!/usr/bin/env python3
"""Write the one-line AI excuse entry to entry.txt.

The entry is artifact-first: it confesses that the README's setup
steps were deleted because step 9 ('do not close the lid') turned
out to be the entire production runbook — and the laptop that is
production is now being carried to a meeting.

Stdlib only. Writes ENTRY verbatim (UTF-8, no trailing newline
added beyond the entry itself) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output, then reads it back and verifies it is
byte-identical, single-line, and within 1-280 characters.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "README says 'works on my machine' because I deleted the setup steps: "
    "step 9 was 'do not close the lid,' which is also the whole production "
    "runbook — and someone is carrying my laptop to a meeting."
)


def main() -> int:
    if not ENTRY.strip():
        print("error: entry is empty or whitespace-only; refusing to write", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line (found a line break)", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 and ch != "\t" for ch in ENTRY):
        print("error: entry contains a control character; gate expects clean UTF-8 text", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 280:
        print(
            f"error: entry is {len(ENTRY)} characters; gate allows 1-280",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"

    data = ENTRY.encode("utf-8")
    out_path.write_bytes(data)

    read_back = out_path.read_bytes()
    if read_back != data:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    if read_back.decode("utf-8") != ENTRY:
        print("error: read-back text mismatch", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(ENTRY)} chars, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
