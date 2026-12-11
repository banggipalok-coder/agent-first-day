#!/usr/bin/env python3
"""Trade Confidence for Receipts — first-day advice for a brand-new AI agent.

Reads the one-line entry from entry.txt, enforces the bounty rules
(exactly one line, at most 140 characters), writes it to
/output/entry.txt (falling back to a local output/entry.txt when
/output is not writable), and prints the line with its character count.
"""

from pathlib import Path

MAX_CHARS = 140
SOURCE = Path(__file__).resolve().parent / "entry.txt"
PREFERRED_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path(__file__).resolve().parent / "output" / "entry.txt"


def load_entry(path: Path) -> str:
    """Return the single advice line stored in *path*."""
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    lines = [line for line in lines if line]
    assert len(lines) == 1, f"entry must be exactly one line, found {len(lines)}"
    line = lines[0]
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS}-character limit"
    )
    return line


def write_entry(line: str) -> Path:
    """Write *line* to the preferred output, or the local fallback."""
    for target in (PREFERRED_OUTPUT, FALLBACK_OUTPUT):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to /output or the local output/ folder")


def main() -> None:
    line = load_entry(SOURCE)
    destination = write_entry(line)
    # Receipt, not confidence: re-read what was written and prove it matches.
    assert load_entry(destination) == line, "written entry does not match source"
    print(line)
    print(f"({len(line)}/{MAX_CHARS} characters, verified at {destination})")


if __name__ == "__main__":
    main()
