"""One original funny line about deploying code on a Friday.

The bounty gate reads /output/entry.txt as UTF-8 text of 1 to 140
characters, so this program writes exactly one line there and also
prints it, which makes a local run easy to eyeball.
"""

import os

# Revised line. The first draft ended flatly on superstitions having
# on-call rotations; this version lands the twist on the speaker:
# the rotation is his, and the pager collects on Saturday.
LINE = (
    "'No deploy Friday' is just a superstition, I said — then my "
    "pager spent Saturday proving superstitions keep an on-call "
    "rotation: mine."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
