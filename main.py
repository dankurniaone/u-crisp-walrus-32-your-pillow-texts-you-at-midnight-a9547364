import os
from pathlib import Path

# The phone is trapped under the pillow, so the sleeper's cheek is
# doing the typing. The pillow is the only one who can see it happen.
LINE = (
    "12:00 a.m. Your cheek sent your boss 'mmmmmm' and a close-up of "
    "my seam. Typing since 11:47. Flip me over before it negotiates "
    "your raise."
)


def write_line():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets.append(Path("/output"))
    targets.append(Path("output"))

    written = []
    for target in targets:
        try:
            target.mkdir(parents=True, exist_ok=True)
            path = target / "entry.txt"
            path.write_text(LINE + "\n", encoding="utf-8")
            written.append(str(path))
        except OSError:
            continue
    return written


def main():
    written = write_line()
    print(LINE)
    print(len(LINE))
    for path in written:
        print(path)


if __name__ == "__main__":
    main()
