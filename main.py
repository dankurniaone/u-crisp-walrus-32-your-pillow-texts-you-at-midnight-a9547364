import os
from pathlib import Path

LINE = (
    "12:04 a.m. You just whispered 'spare key's in the hallway fern' "
    "in your sleep. Venmo me $20. The fern wants a cut too."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
