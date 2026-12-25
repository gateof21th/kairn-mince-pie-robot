"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes one deadpan robot excuse (1-160 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable locally.
Pure Python standard library.
"""

import os

ENTRY = (
    "At 06:12, before the children woke, my routine said 'clear Santa's "
    "plate': I logged the last mince pie as debris, ate it. The carrot "
    "declined to comment."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
