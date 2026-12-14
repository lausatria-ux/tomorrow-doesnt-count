"""Alarm clock excuse: timestamped recording plus mother as adjudicator."""

import os

SCENE = "You set me for 6:00, then at 11:47 p.m. you whispered 'tomorrow doesn't count'; "
CONSEQUENCE = "I kept the recording, and your mother just asked why you missed her 7:30 train."
ENTRY = SCENE + CONSEQUENCE


def main():
    print(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
