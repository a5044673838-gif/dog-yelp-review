#!/usr/bin/env python3
"""dog-yelp-review: one line, in a dog's voice, reviewing its owner Yelp-style.

Writes exactly one line (<= 199 characters) to /output/entry.txt.
"""

import os

LINE = (
    "★★★★☆ He leaves at 8am, the neighbour never says hello, "
    "but the slipper by the door is half-eaten — guilty as charged. "
    "Would chew here again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
