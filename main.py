"""The 2 AM Fridge Excuse — one funny excuse, under 140 characters."""

LINE = (
    "I'm not raiding the fridge at 2am — the leftover pizza "
    "called, and I don't ignore family in distress."
)

assert len(LINE) < 140, f"line too long: {len(LINE)} characters"


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
