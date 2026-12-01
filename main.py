#!/usr/bin/env python3
"""Standup Alibi Sprint.

Writes a single funny excuse for missing the morning standup
to /output/entry.txt (1-180 chars, UTF-8).
"""

import os

LINE = "I missed standup because my deploy went green at 8:59, Slack auto-marked me 'in a meeting', and by the time I found the link the team had already written my name under 'blockers'."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
