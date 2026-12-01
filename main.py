"""Write one short washing-machine joke to /output/entry.txt."""

import os

TEXT = (
    "I found a Lego in my pump filter. I'm not giving it back. "
    "Somewhere in this house, barefoot, at 2 a.m., you'll find out why "
    "I've been so quiet about it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
