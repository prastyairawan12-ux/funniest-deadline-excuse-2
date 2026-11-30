#!/usr/bin/env python3
"""The Funniest Deadline Excuse.

One line, at most 120 characters, giving the funniest excuse a human
gives for missing a deadline. The program writes that line to
/output/entry.txt so the judge can read it.
"""
import os

LINE = "Sorry, I was stuck in the lift for two hours with a man explaining crypto to me."
OUTPUT_PATH = "/output/entry.txt"
# 80 characters — the bounty limit is 120.


def main():
    """Write the entry line to the output file and print it."""
    # The judge reads /output/entry.txt; printing the line keeps local runs visible.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
