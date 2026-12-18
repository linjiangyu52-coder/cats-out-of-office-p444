"""Cat's Out-of-Office entry.

Writes one short line -- the out-of-office auto-reply a cat sets up while
its owner is away on vacation -- to /output/entry.txt, where the grader
reads it. The gate accepts UTF-8 text of 1 to 200 characters, so the line
is checked against that cap before it is written.
"""

import os
from pathlib import Path

LINE = (
    "Cat auto-reply: my human left vacation instructions on the fridge; "
    "I ate page one, so dinner is whenever I scream and urgent mail "
    "goes to whoever holds the can opener."
)


def check(line: str) -> str:
    """Return the line if it fits the gate, else raise before writing."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, over the 200 cap")
    return line


def main() -> None:
    line = check(LINE)
    # OUTPUT_DIR lets a local run write somewhere writable; the grader
    # leaves it unset and the line lands in /output/entry.txt.
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)
    print(f"{len(line)} characters, written to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
