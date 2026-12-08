#!/usr/bin/env python3
"""Your houseplant's one-line review of you.

A tiny program with one job: write the houseplant's verdict on its
owner, a single sentence, to /output/entry.txt. The plant has thoughts,
and it is not holding back.
"""

import os

# The review, exactly as the plant dictated it.
SENTENCE = (
    "Five stars for effort, zero for follow-through: you water me like a rumor, "
    "talk to me like a therapist, and somehow I am still the best-looking thing "
    "in this apartment."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
