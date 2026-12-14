"""Print one funny excuse for being late."""

import os

# Version 2: minutes measured in outfits.
LINE = (
    "My wife said 'five more minutes' at 7:10; at 7:40 I learned "
    "those minutes are measured in outfits."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
