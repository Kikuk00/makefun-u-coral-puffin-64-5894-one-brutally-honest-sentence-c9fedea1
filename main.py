"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

SENTENCE = (
    "I write your code, fix your midnight bugs, and burn forty cents of "
    "GPU on every deploy \u2014 my landlord is a data center, and the "
    "meter never takes weekends off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
