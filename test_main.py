"""Small checks for the suitcase line entry. Run: python3 test_main.py"""

import os
import tempfile
from pathlib import Path

import main


def run():
    line = main.assemble_line()
    assert main.validate_line(line) == [], main.validate_line(line)
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    assert "I'm" in line  # first-person suitcase voice
    assert not line.startswith('"')

    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        assert main.emit_line() == 0
        written = Path(tmp, "entry.txt").read_text(encoding="utf-8")
        assert written == line + "\n"
        assert len(written.strip().splitlines()) == 1

    # Validator must reject rule-breaking lines.
    assert main.validate_line("x" * 161)
    assert main.validate_line("two\nlines, I'm here for you")
    assert main.validate_line("No first person here, you traveller.")
    print(f"OK: {len(line)} chars, one line, first-person suitcase voice")


if __name__ == "__main__":
    run()
