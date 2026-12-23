#!/usr/bin/env python3
"""Write one dying-phone comedy line to the make.fun output file.

The joke gives the phone a petty final choice: instead of a noble
goodbye at 3%, it spends its last breath revealing that the charger
was in the drawer its owner had already checked twice.
"""

import os
from pathlib import Path


LINE = (
    "I'm at 3%, so my dying words will be petty: "
    "your charger is in the drawer you already checked twice."
)


def output_path() -> Path:
    """Return the grader path, with local fallbacks for development."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "entry.txt"


def validate(line: str) -> None:
    """Fail loudly if the entry would break the competition gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if "3%" not in line:
        raise ValueError("entry must be spoken by a phone at 3% battery")


def main() -> None:
    validate(LINE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {destination}")


if __name__ == "__main__":
    main()
