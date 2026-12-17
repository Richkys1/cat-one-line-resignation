# SPDX-License-Identifier: MIT
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

# 22 words: formal register, one specific grievance, deadpan sting at the end.
LINE = (
    "Dear Management, I resign effective immediately: after screaming "
    "through 1,000 closed bathroom doors, I see my supervision is "
    "neither valued nor required."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
