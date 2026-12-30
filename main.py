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
    # Grader reads entry.txt from $MAKEFUN_OUTPUT_DIR, or /output by default.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    except OSError:
        pass  # stdout still carries the sentence if the dir is unwritable


if __name__ == "__main__":
    main()
