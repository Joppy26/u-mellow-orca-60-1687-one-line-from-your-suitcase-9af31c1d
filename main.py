#!/usr/bin/env python3
"""Write one line spoken by a suitcase right after the trip."""

import os
from pathlib import Path

LINE = (
    "Seven days unopened by the front door, still marinating in your "
    "wet swim trunks and a snow globe you swore was 'for your mom.'"
)


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output / "entry.txt"
    return Path("./output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} out of range 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
