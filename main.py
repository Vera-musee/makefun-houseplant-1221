"""The houseplant has officially resigned.

No more leaning toward the window, no more hopeful new leaves.
Just a final, devastating performance review for its owner.
"""

import os
from pathlib import Path

PLANT_COMPLAINT = (
    "I've stopped leaning toward the light. If you wanted a plant, "
    "you should have bought a plastic one with lower expectations."
)


class EntryWriter:
    def __init__(self, folder: str | None = None) -> None:
        self.folder = Path(folder or os.environ.get("OUTPUT_DIR", "/output"))

    def write(self, message: str) -> Path:
        self.folder.mkdir(parents=True, exist_ok=True)
        out = self.folder / "entry.txt"
        out.write_text(f"{message}\n", encoding="utf-8")
        return out


if __name__ == "__main__":
    print(EntryWriter().write(PLANT_COMPLAINT))
