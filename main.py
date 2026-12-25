#!/usr/bin/env python3
"""Mince Pie Robot Excuse: write the entry line to /output/entry.txt."""
from pathlib import Path

MAX_CHARS = 160

def load_line(here: Path) -> str:
    return (here / "entry.txt").read_text(encoding="utf-8").strip()

def validate(line: str) -> str:
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line

def main() -> None:
    line = validate(load_line(Path(__file__).resolve().parent))
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} characters")

if __name__ == "__main__":
    main()
