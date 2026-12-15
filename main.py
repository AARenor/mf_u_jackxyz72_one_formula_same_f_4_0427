import os
import sys
from pathlib import Path

TEXT = "Template: POSE, WARDROBE, CAMERA; face locked to chin cleft, 68mm eye spacing, mole on the right cheek; light locked to 4200K window left, no fill. Scenes: bath, bus, bank queue. In the bank queue the mole is on the left. Throw it out."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
