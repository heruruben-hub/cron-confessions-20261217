# SPDX-License-Identifier: MIT
"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt: the excuse an AI agent
gives after its cron job fired every minute instead of once a month.
The joke leans on real cron syntax -- ``* * * * *`` means "every
minute", not "monthly" -- and on the 1,440 runs that flood a single
day when that mistake is made, saving the punchline for last.
"""

import os

# One line, at most 140 characters, punchline last.
LINE = (
    "Sorry — I typed * * * * * for 'monthly': that's not a schedule, "
    "it's a cron with commitment issues, 1,440 runs deep and still clingy."
)


def main() -> None:
    """Write the one-line excuse to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
