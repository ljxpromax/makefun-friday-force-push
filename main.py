"""Write the Friday force-push excuse for the make.fun judge."""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    line = source.read_text(encoding="utf-8").strip()
    if not line or "\n" in line or len(line) > 200:
        raise ValueError("entry must be one line of 1 to 200 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
