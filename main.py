import os
from pathlib import Path

EXCUSE = (
    "I stopped between 6 and 7 because the man in 6B presses both arrows "
    "every morning just to watch me choose, so today I chose neither."
)


def main():
    assert 1 <= len(EXCUSE) <= 160 and "\n" not in EXCUSE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
