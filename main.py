#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — one line, written deterministically.

The clock has already bragged to the toaster. The owner now has to make
the brag true by becoming vertical. See STUDY.md for the brief analysis,
the 36 candidates scored, and why this line won.
"""

import os
from pathlib import Path

LINE = "Morning. I already bragged to the toaster that you'd be vertical by now."


def validate(line: str) -> str:
    """Enforce the gate: UTF-8 text, 1-140 chars, ends with a period.

    Checked on every run so a future edit to LINE can never silently
    ship an invalid entry past the sealed scorer.
    """
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert line.endswith("."), "entry must end with a period"
    assert "\n" not in line, "entry must be a single line"
    line.encode("utf-8")  # raises if not encodable
    return line


def output_path() -> Path:
    """Prefer /output/entry.txt; fall back to ./entry.txt when unwritable."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    target = Path("/output")
    try:
        target.mkdir(parents=True, exist_ok=True)
        probe = target / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return target / "entry.txt"
    except OSError:
        return Path("entry.txt")


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars ({len(line.encode('utf-8'))} bytes) to {path}")
    print(line)


if __name__ == "__main__":
    main()
