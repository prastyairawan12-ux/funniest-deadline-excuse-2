#!/usr/bin/env python3
"""The Funniest Deadline Excuse — writes the entry line to /output/entry.txt."""
import os

LINE = "Sorry, I was stuck in the lift for two hours with a man explaining crypto to me."
# 80 characters — the bounty limit is 120.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
