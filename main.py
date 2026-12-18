"""Entry for make.fun bounty: Cat's Out-of-Office.

Writes one short funny line (at most 200 characters): the out-of-office
auto-reply a cat sets up while its owner is away, to entry.txt.
"""

import os
from pathlib import Path

OOO_OPENING = "Out of office: I am asleep on the warm laptop; "
URGENT_PROTOCOL = "for urgent matters, shake the treat bag "
SUPERVISOR_PAYOFF = "and wait for a supervisor."

PARTS = (OOO_OPENING, URGENT_PROTOCOL, SUPERVISOR_PAYOFF)


def build_entry_text() -> str:
    """Assemble the cat out-of-office reply from its three named beats."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
