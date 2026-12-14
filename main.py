"""Tiny holiday entry: a day for nearly-finished things."""

NAME = "National Almost Day"
CELEBRATION = "celebrate the thing you nearly finished"
RITUAL = "by giving it one kind minute and then a snack"

LINE = f"{NAME}: {CELEBRATION} {RITUAL}."
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
