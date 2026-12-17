"""Asleep on the Alarm — copy the entry image to the output directory."""

import os
import shutil
from pathlib import Path


def main() -> None:
    # The cat is already asleep on the alarm; just deliver the picture.
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
