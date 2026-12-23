"""One Line From Your Suitcase After the Trip -- entry writer.

Three original candidates were drafted for this brief:

1. You sat on me to zip me shut, made me carry three snow globes home,
   then left me by the door for a week -- I still smell like airport carpet.
2. I survived baggage claim, your souvenir mugs, and being sat on to
   close -- so why am I still unopened by the door, holding your dirty socks?
3. It's day seven by the front door and I'm still zipped shut, marinating
   in damp swimwear and a snow globe you swore was for your mum.

Candidate 3 was kept: it is the tightest, and in one breath it lands the
week unopened by the door, the damp swimwear everyone recognises, and a
souvenir with a specific excuse attached. "Marinating" does the complaining
without a second sentence.

The program prints the line and writes it, UTF-8, as the only line of
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output, falling back to
./entry.txt when that directory cannot be created). Stdlib only, no
network, no randomness: repeated runs are byte-identical.
"""

import sys
from os import environ
from pathlib import Path


def assemble_line():
    """Build the suitcase's line from its beats; the validator checks it."""
    when = "It's day seven by the front door"
    state = "and I'm still zipped shut,"
    complaint = "marinating in damp swimwear"
    souvenir = "and a snow globe you swore was for your mum."
    return " ".join([when, state, complaint, souvenir])


def validate_line(line):
    """Check the finished line against the competition's rules."""
    faults = []
    if "\n" in line or "\r" in line:
        faults.append("line spans more than one line")
    if not 1 <= len(line) <= 160:
        faults.append(f"line has {len(line)} characters, not 1-160")
    if line != line.strip():
        faults.append("line has leading or trailing whitespace")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        faults.append("line is wrapped in quotes")
    if "  " in line:
        faults.append("line holds a double space")
    # First-person suitcase voice: it must speak as itself, to its owner.
    if "I'm" not in line:
        faults.append("line is not in the suitcase's first-person voice")
    if "you" not in line.lower():
        faults.append("line does not address the traveller")
    for must in ("day seven", "front door", "zipped shut",
                 "damp swimwear", "snow globe"):
        if must not in line:
            faults.append(f"line lost its detail: {must}")
    return faults


def output_path():
    """Resolve where entry.txt goes, preferring the harness directory."""
    configured = environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = [Path(configured)] if configured else [Path("/output")]
    for directory in candidates:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            return directory / "entry.txt"
        except OSError:
            continue
    return Path("./entry.txt")


def emit_line():
    line = assemble_line()
    faults = validate_line(line)
    if faults:
        for fault in faults:
            print(f"FAIL: {fault}", file=sys.stderr)
        return 1
    assert 1 <= len(line) <= 160 and "\n" not in line
    print(line)
    target = output_path()
    target.write_text(line + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8") != line + "\n":
        print("FAIL: entry.txt read-back mismatch", file=sys.stderr)
        return 1
    print(f"chars: {len(line)}, wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit_line())
