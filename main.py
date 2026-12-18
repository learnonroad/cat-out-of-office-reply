"""Entry for make.fun bounty: Cat's Out-of-Office.

Writes one short funny line (at most 200 characters): the out-of-office
auto-reply a cat sets up while its owner is away, to entry.txt.
"""

import os
from pathlib import Path

ENTRY_TEXT = "Out of office: I am asleep on the warm laptop; for urgent matters, shake the treat bag and wait for a supervisor."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
