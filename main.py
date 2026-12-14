"""Print one funny excuse for being late."""

import os

# Version 4: the sign is older than the building.
LINE = (
    "The sign said 'back in 5 minutes,' so I waited to return the "
    "form; the sign is older than the building."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
