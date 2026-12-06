#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting my own Wi-Fi to /output/entry.txt.
The line follows the winning one-liner pattern: a named second person acts
(my ex, the family group chat), an exact time (6:47 pm), a concrete
betrayal (full bars, dropped call, blames the walls), and it ends with an
action (renamed it, blocked it) rather than a static image.
"""

import os

LINE = (
    "My Wi-Fi shows full bars, drops my call at 6:47 pm, blames the walls "
    "\u2014 so I renamed it after my ex and blocked it from the family group chat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
