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
    # One line, no newline inside: the gate counts every byte, and a stray
    # newline would both waste a character and break the "one line" brief.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY.encode("utf-8")) <= 159, f"entry is {len(ENTRY.encode('utf-8'))} bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
