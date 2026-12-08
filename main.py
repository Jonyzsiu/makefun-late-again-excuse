"""Late Again: The One-Line Excuse-Off.

Writes one original excuse for arriving late to /output/entry.txt.

The line treats the alarm clock as a relationship that needs therapy:
the alarm rang, I negotiated with it, and traffic stood by as a
witness. It twists two stock late excuses (alarm, traffic) into one
fresh, specific scene that a real person could actually say out loud
on walking in late — the laugh comes from the surprise turn, not
from a pun spelled out for the listener. One sentence, no links, no
wallet addresses. Deterministic: no network, no randomness, no clock.
"""

import re
from pathlib import Path

OUT = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 140

# A link or a wallet address would break the brief, so refuse them
# here instead of trusting the sentence to stay clean.
FORBIDDEN = re.compile(r"https?://|www\.|\b0x[0-9a-fA-F]{4,}\b")

# Beat 1: the setup — the alarm is not broken, the relationship is.
SETUP = "My alarm and I are in couples therapy"
# Beat 2: the turn — I argued with it, and traffic saw everything.
TURN = "it rang, I negotiated, and traffic witnessed the whole thing"


def build_line() -> str:
    return f"{SETUP}; {TURN}."


def validate_line(line: str) -> str:
    """Gate guard: the sealed scorer only accepts 1-140 chars of real text."""
    if not line.strip():
        raise SystemExit("line is blank")
    if len(line) < MIN_LENGTH or len(line) > MAX_LENGTH:
        raise SystemExit(f"line is {len(line)} chars, must be {MIN_LENGTH}-{MAX_LENGTH}")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if FORBIDDEN.search(line):
        raise SystemExit("line must not contain a link or wallet address")
    if not line.rstrip().endswith((".", "!", "?")):
        raise SystemExit("line must end as one finished sentence")
    return line


def main() -> None:
    line = validate_line(build_line())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
