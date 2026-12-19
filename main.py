"""PillowTexts: your pillow texts you at midnight."""

from pathlib import Path

LINE = (
    "12:00 a.m. Your cheek sent your boss 'mmmmmm' and a close-up of my seam. "
    "Typing since 11:47. Flip me over before it negotiates your raise."
)


def main() -> None:
    paths = [
        Path.cwd() / "entry.txt",
        Path(__file__).resolve().parent / "entry.txt",
    ]
    for path in paths:
        try:
            path.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
