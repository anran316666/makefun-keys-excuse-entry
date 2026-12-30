"""One-sentence excuse, spoken by the keys themselves."""

import os
from pathlib import Path

SENTENCE = (
    "We only stepped inside for one second to check the stove was off, "
    "and the door, which has never once thanked us for opening it, "
    "slammed shut like it had been waiting years for revenge."
)


def main() -> None:
    print(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        dest = Path(out_dir) / "entry.txt"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
