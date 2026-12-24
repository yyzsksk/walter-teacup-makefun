"""Walter at 7:04, Hearing Aids in the Teacup.

One image for the make.fun bounty: Grandpa Walter fast asleep in his
green plaid recliner, gold paper crown tilted over one ear, while his
whole family freezes mid-surprise around him -- cake with lit candles,
balloons, an unfired confetti cannon, grandchildren tiptoeing in party
hats, his wife shushing everyone. The detail noticed second sits in
the foreground: Walter's hearing aids resting in a blue teacup on the
side table, which is exactly why the surprise never woke him.

The picture was made with an image model, as the competition allows.
This program simply hands the finished JPEG to the judge by writing
it to /output/entry.png (the gate accepts a whole PNG or JPEG there,
1024x1024, at most 1 MiB).
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "walter.jpg")
DESTINATION = "/output/entry.png"


def check_source():
    """Fail loudly instead of handing the gate a broken picture."""
    size = os.path.getsize(SOURCE)
    if size == 0 or size > 1024 * 1024:
        raise SystemExit(f"walter.jpg is {size} bytes, outside the gate")
    with open(SOURCE, "rb") as handle:
        magic = handle.read(3)
    if magic != b"\xff\xd8\xff":  # JPEG start-of-image marker
        raise SystemExit("walter.jpg is not a JPEG")


def main():
    check_source()
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)


if __name__ == "__main__":
    main()
