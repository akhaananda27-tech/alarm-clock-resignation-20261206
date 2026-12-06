# SPDX-License-Identifier: MIT
"""Print the alarm clock's resignation letter.

Reads resignation.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt),
printing it to stdout as well. No network at runtime.

The letter is one line: the alarm clock's resignation after five years
of nine-minute snooze abuse, handing the snooze button to its owner.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    # strip() removes only the trailing newline; the letter itself
    # is a single line and must reach the output byte-identical.
    line = (HERE / "resignation.txt").read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
