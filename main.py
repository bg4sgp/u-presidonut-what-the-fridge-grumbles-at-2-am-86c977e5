import os

LINE = (
    "2 AM: I keep your apology cake, spare batteries, and 2019 baking soda"
    "—stare once more and the freezer hears everything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
