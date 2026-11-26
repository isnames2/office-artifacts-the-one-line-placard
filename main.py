"""Office artifact placard: a ritual stapler, c. 1200 BCE.

Writes one museum placard line (1-180 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Pure Python standard library;
output is byte-identical on every run.
"""

import os
from pathlib import Path

ENTRY = (
    # Gate: 1-180 characters; this line is 167.
    "Ritual stapler, c. 1200 BCE. Cast bronze, iron jaws. Used to "
    "bind supplicants' petitions to the temple door; the donor, a "
    "junior priest, was promoted within the month."
)


def main() -> None:
    # Competition gate: the placard line must be 1-180 characters.
    assert 1 <= len(ENTRY) <= 180, f"ENTRY is {len(ENTRY)} chars, outside 1-180 gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
