#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes the single sentence Mom repeats most often to /output/entry.txt.
Python 3.13, standard library only. Deterministic: same bytes every run.
"""

import os

LINE = "Eat, eat \u2014 I didn't stand over a hot stove all day so the food could just sit there looking at you."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
