"""Write one fridge complaint line to /output/entry.txt."""

import os

LINE = (
    "Stop calling me empty — I'm holding fourteen open sauces, "
    "a half-lemon from last week, and the brief optimism you had "
    "when you bought that spinach."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
