"""Print one funny excuse for being late."""

import os

# Version 1 (champion): the one-minute ladder.
LINE = (
    "I was ready at 8:40, then my neighbor said 'quick question' and "
    "asked me to hold her ladder 'for one minute.' It was not one minute."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
