"""Write the washing machine's single line to /output/entry.txt.

The entry stays deterministic: no clock, no randomness, no network access.
"""

from pathlib import Path

OUTPUT_DIR = Path("/output")
ENTRY_FILE = OUTPUT_DIR / "entry.txt"

SPEECH = (
    "You sit on me to reach the top shelf. I let you. "
    "Remember that when the spin starts."
)


def emit() -> None:
    """Create the output directory, then write the line with no trailing newline."""
    # parents=True creates /output itself; exist_ok keeps a warmed directory usable.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(SPEECH, encoding="utf-8")


if __name__ == "__main__":
    emit()
