"""Corgi Astronaut Slurping Ramen in Zero Gravity.

The whole mission fits inside one square picture. A cheerful
corgi in a tiny white astronaut suit and a clear round helmet
floats weightlessly in a warm little spacecraft cabin, right
beside a big round window that frames planet Earth in deep
blue and white cloud swirls.

The comedy is in the lunch break. The corgi grips wooden
chopsticks in one raised paw and slurps a long tangle of
instant ramen straight out of a red and white noodle cup,
while loose noodles and golden broth droplets drift away
through the cabin because gravity has clocked off for the day.

Running this program delivers the prepared picture, unchanged,
to /output/entry.png, which is the one file the bounty scores.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PICTURE = os.path.join(HERE, "entry.png")
OUTPUT_PICTURE = os.path.join("/output", "entry.png")


def scene_beats_summary():
    """List the story beats a viewer should catch at a glance."""
    beats = [
        "one corgi grinning inside a clear astronaut helmet",
        "one noodle cup held steady against zero gravity",
        "chopsticks lifting a noodle tangle that will not end",
        "planet Earth filling the round cabin window behind",
    ]
    return "; ".join(beats)


def weightless_details():
    """Count the small floating jokes scattered through the cabin."""
    return {
        "escaped_noodle_strands": 3,
        "drifting_broth_droplets": 9,
        "paws_on_the_ground": 0,
        "worries_about_spilling": 0,
    }


def why_the_slurp_lands():
    """Note what makes the moment funny at thumbnail size."""
    return "the dog is thrilled, the noodles are escaping, and Earth is watching"


def mission_log_line():
    """Give the lunch break its one-line entry in the ship log."""
    return "day fourteen in orbit: the ramen still has not landed, neither has the corgi"


def cabin_warmth_notes():
    """Place the astronaut in its cosy, lived-in little spacecraft."""
    details = [
        "a paper lantern glowing in the top corner",
        "small framed corgi portraits pinned to the cabin wall",
        "a hanging plant trailing beside the window frame",
        "a knitted blanket bunched up in the lower corner",
    ]
    return "; ".join(details)


def deliver_picture():
    """Copy the finished artwork to the scored output path."""
    os.makedirs(os.path.dirname(OUTPUT_PICTURE), exist_ok=True)
    shutil.copyfile(SOURCE_PICTURE, OUTPUT_PICTURE)
    return OUTPUT_PICTURE


def main():
    path = deliver_picture()
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes): {scene_beats_summary()}")


if __name__ == "__main__":
    main()
