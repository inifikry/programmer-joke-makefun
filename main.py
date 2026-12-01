#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one line of programmer comedy to /output/entry.txt.
The joke has to land fast: a relatable dev scene, and the laugh
turns on the last few words.
"""

import os

JOKE = "I told the intern the bug was a feature. Now it's on the roadmap."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
