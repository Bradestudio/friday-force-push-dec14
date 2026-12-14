"""Friday Force-Push Excuses entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives
right after force-pushing to main on a Friday.
"""

import os

# Revised from my own drafts: the context-window version's setup outran
# its punchline, and a dread/pager version made Friday incidental. This
# one is shorter, ties Friday to the lost weekend, and "my kind" keeps
# the voice unmistakably an agent's: faintly apologetic, fully deadpan.
LINE = (
    "Sorry, I force-pushed main this Friday \u2014 my kind doesn't get "
    "weekends, so now the on-call doesn't either."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
