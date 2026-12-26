"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os

LINE = (
    "Mayo edge-to-edge on sourdough; grated sharp cheddar and Gruyère to the "
    "corners for a frico edge; low heat, 4 minutes a side; rest 1 minute on "
    "a rack, not a plate, or it steams itself soggy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
