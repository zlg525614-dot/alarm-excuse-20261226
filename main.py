"""Alarm clock excuse, final wording: one guilty line to /output/entry.txt."""

import os

ALARM_EXCUSE_LINE = (
    "I watched you kick your phone off the bed onto the hardwood at three, "
    "and after witnessing a cold-blooded execution like that, "
    "I kept my alarm firmly to myself."
)
OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ALARM_EXCUSE_LINE)


if __name__ == "__main__":
    main()
