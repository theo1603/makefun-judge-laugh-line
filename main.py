"""Make the Judge Laugh in One Line.

Writes exactly one funny line to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.

Revision note: the first draft (an AI writing wedding vows) was a decent
one-beat gag, but its punchline lands in the middle and the joke is over
before the sentence ends. This line is a tiny story instead: a familiar
setup, a two-step escalation, and the laugh lands on the very last word.
"""

import os

LINE = "I finally taught my dog to fetch my slippers. Now he brings me the neighbour's slippers, the neighbour's mail, and \u2014 once \u2014 the neighbour."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
