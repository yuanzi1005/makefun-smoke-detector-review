"""A restaurant review written by the smoke detector.

The joke: the detector treats its own alarm as a standing ovation
that nobody asked for, and rates the meal one star for it.
"""

import os

# 85 decibels is the detector's only volume setting, and its whole review.
ENTRY = (
    "One star: the toast set me off before the steak even landed, "
    "so dinner got one standing ovation—from the ceiling, at 85 "
    "decibels, with no encore requested."
)

assert len(ENTRY) <= 180, len(ENTRY)
assert "\n" not in ENTRY


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
