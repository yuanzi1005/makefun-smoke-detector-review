"""A kitchen smoke detector reviews dinner, in one line.

The joke is a reviewer's verdict delivered by the one witness
who cannot stay quiet: the toast triggers the alarm before the
steak even reaches the table, so the meal's only applause is
the detector itself, sounding off from the ceiling. The
standing-ovation turn lands the laugh, and the 85-decibel
detail proves the reviewer really is the alarm, not a guest
with a grudge. No encore requested: nobody at that table wants
a second course, least of all the ceiling.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "One star: the toast set me off before the steak even "
    "landed, so dinner got one standing ovation—from the "
    "ceiling, at 85 decibels, with no encore requested."
)


def main() -> None:
    # One line, at most 180 characters, per the bounty gate.
    assert len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # Verdict first, ovation second, decibels as the signature;
    # the toast, not the steak, is what convicts the kitchen.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
