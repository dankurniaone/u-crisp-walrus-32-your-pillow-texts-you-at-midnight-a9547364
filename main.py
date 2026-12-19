"""PillowTexts: your pillow texts you at midnight."""

import os
from pathlib import Path

LINE = (
    "12:00 a.m. Your cheek sent your boss 'mmmmmm' and a close-up of my seam. "
    "Typing since 11:47. Flip me over before it negotiates your raise."
)


def main() -> None:
    destinations = []
    env_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if env_dir:
        destinations.append(Path(env_dir))
    destinations.extend([Path("/output"), Path("./output")])
    # The env dir often points at one of the fallbacks; write it once.
    destinations = list(dict.fromkeys(destinations))

    written = 0
    for directory in destinations:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            written += 1
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt to any output path")
    print(LINE)


if __name__ == "__main__":
    main()
