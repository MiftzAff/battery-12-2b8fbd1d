"""One line: a phone battery's excuse for dying at 12 percent."""

from pathlib import Path

LINE = (
    "I didn't die at 12% — I retired early after a lifetime funding "
    "your max brightness and 47 'research' tabs."
)


def main() -> None:
    try:
        Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(
            LINE + "\n", encoding="utf-8"
        )
    print(LINE)


if __name__ == "__main__":
    main()
