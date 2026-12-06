# SPDX-License-Identifier: MIT
"""Print the alarm clock's resignation letter.

Reads resignation.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt),
printing it to stdout as well. No network at runtime.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    line = (HERE / "resignation.txt").read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
