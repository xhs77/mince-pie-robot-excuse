#!/usr/bin/env python3
"""Entry program: writes the one-line entry to /output/entry.txt."""
from pathlib import Path

def load_line(here):
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(line) <= 160, "line length gate"
    assert "\n" not in line, "exactly one line"
    return line

def main():
    line = load_line(Path(__file__).resolve().parent)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} characters")

if __name__ == "__main__":
    main()
