#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — writes the one-line excuse to /output/entry.txt.

Entry C15, blind-vote champion: won a 16-candidate tournament 2-1, 2-0, 2-1,
2-1 (final vs C4) across two judge models in both orders. Straight-face
premise the field is unlikely to use: a funeral procession for a traffic
light, and the politeness of not overtaking it.
"""
import os

ENTRY = "I got caught behind a funeral procession for a traffic light, and honestly it felt disrespectful to overtake."

def main():
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
