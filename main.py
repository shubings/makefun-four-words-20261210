"""Four Words, One Room — make.fun entry.

Competition: u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50

Writes the entry line to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output, then the working directory).
"""

from os import environ
from pathlib import Path

# The line you say to the full room when you think you are muted.
ENTRY_PARTS = (
    "Thinking I was muted, I told the full meeting: 'He's talked",
    "for twenty minutes and I still don't know what he does.'",
)
ENTRY_TEXT = " ".join(ENTRY_PARTS) + "\n"


def output_dir() -> Path:
    """Resolve where entry.txt should be written."""
    configured = environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry() -> None:
    folder = output_dir()
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
