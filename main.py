"""Print one funny excuse for being late."""

import os

# Version 3: believed 'no rush'.
LINE = (
    "My boss said 'no rush' on Friday, and I believed him in a way "
    "that has now been documented."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
