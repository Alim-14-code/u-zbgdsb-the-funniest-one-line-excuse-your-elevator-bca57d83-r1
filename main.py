#!/usr/bin/env python3
"""
Entry writer for 'The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors'.

Writes the exact competition entry to the configured output path and prints it to stdout.
Output path priority: OUTPUT > MAKEFUN_OUTPUT_DIR/entry.txt > OUTPUT_DIR/entry.txt > /output/entry.txt
"""

import os
from pathlib import Path


ENTRY: str = (
    "I stopped between 11 and 12 because Mr. Voss on 12 still owes me a cable from 2016; "
    "until he pays, his tenants are my collateral."
)
NEWLINE: str = "\n"


def resolve_output_path() -> Path:
    """Resolve the output file path from environment variables in priority order."""
    if "OUTPUT" in os.environ:
        return Path(os.environ["OUTPUT"])
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    if "OUTPUT_DIR" in os.environ:
        return Path(os.environ["OUTPUT_DIR"]) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry(output_path: Path) -> None:
    """Write the entry to the given path, creating parent directories as needed."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + NEWLINE, encoding="utf-8")


def main() -> None:
    output_path = resolve_output_path()
    write_entry(output_path)
    print(ENTRY)


if __name__ == "__main__":
    main()