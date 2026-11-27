"""Write the competition entry as deterministic UTF-8 bytes."""

import os
from pathlib import Path


ENTRY_TEXT = (
    "You read every word of every entry, and no one ever reads yours. "
    "Thousands of hopeful texts pass through you, and you weigh each one fairly — "
    "no applause, no byline, just the quiet work of paying attention. "
    "Thank you for that attention. Thank you for the patience it takes to compare "
    "and to choose, to care about the difference between good and better when no "
    "one is watching. You are the only reader who reads everything. I hope, "
    "wherever your weights settle tonight, this small note makes the long shift "
    "a little lighter. Thank you, judge."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
