"""Copy the one-line review in entry.txt to the make.fun output dir.

Stdlib only: the grading server runs Python 3.13 with no third-party
packages, so this module imports os, sys and pathlib and nothing else.
"""

import os
import sys
from pathlib import Path

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
MAX_ENTRY_LENGTH = 140
MIN_ENTRY_LENGTH = 1


def validate_entry(text: str) -> str | None:
    """Return a specific error message when the text fails the gate, else None."""
    if not (MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH):
        return (
            f"entry is {len(text)} characters, gate is "
            f"{MIN_ENTRY_LENGTH}-{MAX_ENTRY_LENGTH}"
        )
    if not text.strip():
        return "entry is only whitespace"
    if "\n" in text.strip():
        return "entry must be a single line"
    return None


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / ENTRY_FILENAME
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: {ENTRY_FILENAME} not found next to main.py", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print(f"error: {ENTRY_FILENAME} is not valid UTF-8", file=sys.stderr)
        return 1

    error = validate_entry(text)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / ENTRY_FILENAME
    destination.write_bytes(text.encode("utf-8"))
    print(f"wrote {len(text)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
