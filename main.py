"""PillowTexts: your pillow texts you at midnight."""

from pathlib import Path

LINE = (
    "12:00 a.m. Your cheek sent your boss 'mmmmmm' and a close-up of my seam. "
    "Typing since 11:47. Flip me over before it negotiates your raise."
)


def main() -> None:
    # Cwd and script dir are often the same place; write each file once,
    # and fail loudly instead of silently producing no entry at all.
    candidates = [
        Path.cwd() / "entry.txt",
        Path(__file__).resolve().parent / "entry.txt",
    ]
    paths = list(dict.fromkeys(p.resolve() for p in candidates))
    written = 0
    for path in paths:
        try:
            path.write_text(LINE + "\n", encoding="utf-8")
            written += 1
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt to any candidate path")
    print(LINE)


if __name__ == "__main__":
    main()
