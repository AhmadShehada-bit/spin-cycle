"""Write one short washing-machine joke to /output/entry.txt."""

import os

TEXT = (
    "You sit on me to reach the top shelf. I let you. "
    "Remember that when the spin starts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
