"""Write one short washing-machine joke to /output/entry.txt."""

import os

TEXT = (
    "I found a Lego in my filter. I'm not giving it back. "
    "One day you'll step on it barefoot, and I'll finally know peace."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
