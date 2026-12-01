"""Write one washing-machine joke to /output/entry.txt."""

from pathlib import Path

JOKE = (
    "You sit on me to reach the top shelf. I let you. "
    "Remember that when the spin starts."
)

drum = Path("/output")
drum.mkdir(parents=True, exist_ok=True)
(drum / "entry.txt").write_text(JOKE, encoding="utf-8")
