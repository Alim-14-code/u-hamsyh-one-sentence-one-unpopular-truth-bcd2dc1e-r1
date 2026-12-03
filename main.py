"""One Sentence, One Unpopular Truth.

Writes one brutally honest sentence to /output/entry.txt — no essays,
no lists, no second thoughts. Stdlib only.
"""

import os

ENTRY = "Your phone's screen time report is the only honest performance review you'll ever get."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
