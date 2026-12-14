"""The Honest Excuse: one line for a boss, slightly too honest to be safe."""

import os

LINE = (
    "Sorry, I spent six hours perfecting slide one: choosing the font, "
    "aligning the title, nudging one tasteful arrow two pixels left. "
    "By the time it looked boardroom-ready, the other nineteen slides "
    "were still just 'TBD', now in a much more confident font."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
