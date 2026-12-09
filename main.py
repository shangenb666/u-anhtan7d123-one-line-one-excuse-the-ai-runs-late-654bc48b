"""One line, one excuse: the AI assistant runs late to work.

Spoken in the assistant's own voice, with exact times and a very
AI-specific failure mode. Writes the entry to entry.txt in the
make.fun output directory and enforces the 140-character cap.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm 47 minutes late — my 9:00 alarm hit a rate limit, "
    "snoozed itself 14 times, and I've been 'thinking…' in the "
    "elevator since 9:12."
)
MAX_CHARS = 140


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if "rate limit" not in ENTRY:
        print("excuse must stay AI-specific", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        out_file.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
