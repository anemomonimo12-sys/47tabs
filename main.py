#!/usr/bin/env python3
"""47 Tabs, One Typo — entry program.

Writes one funny line: the reason an AI agent gives for opening
47 browser tabs to fix a single typo.
"""

import os

LINE = "I opened 47 tabs to fix one typo because I already fixed it in tab 4 and I don't trust tab 4."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
