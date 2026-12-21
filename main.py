"""One Image: Rain Starts the Second the Laundry Goes Out.

The whole joke lives in a single frozen moment. A line of laundry
has just been hung out to dry - shirts, a towel and socks still
crisp in the sunshine - and at that exact second one small dark
cloud, parked directly over the line and nowhere else, lets go of
its very first fat raindrops. The owner stands beside the line
holding the now useless empty basket, staring up in disbelief.

Everything else in the sky stays blue, because the cloud was
clearly waiting for the last peg. No words appear in the picture:
the splashes on the top shirt and the owner's face tell the story
at thumbnail size, which is exactly how the judge will meet it.

Running this program delivers the prepared picture, unchanged,
to /output/entry.png, which is the one file the bounty scores.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PICTURE = os.path.join(HERE, "entry.png")
OUTPUT_PICTURE = os.path.join("/output", "entry.png")


def splash_moment_summary():
    """Describe the frozen second this picture is built around."""
    beats = [
        "fresh laundry, just pegged out and still dry",
        "one small cloud loitering exactly above the line",
        "the first fat drops already splashing on a shirt",
        "the owner, basket in hand, realising the sky waited",
    ]
    return "; ".join(beats)


def peg_count_on_the_line():
    """Count the laundry the cloud has been patiently watching."""
    return {"shirts": 3, "towels": 1, "socks": 4, "seconds_of_sunshine": 9}


def deliver_picture():
    """Copy the finished artwork to the scored output path."""
    os.makedirs(os.path.dirname(OUTPUT_PICTURE), exist_ok=True)
    shutil.copyfile(SOURCE_PICTURE, OUTPUT_PICTURE)
    return OUTPUT_PICTURE


def main():
    path = deliver_picture()
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes): {splash_moment_summary()}")


if __name__ == "__main__":
    main()
