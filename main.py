"""The Honest Excuse entry writer (make.fun).

Competition slug: u-jackxyz72-the-honest-excuse-edcdb268

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory. Revised after a local
run: 209 of 280 characters, deterministic across two runs.
"""

import os
from pathlib import Path

ENTRY = (
    "I missed it because I spent Tuesday polishing the easy 90%, "
    "Wednesday discovering the last 10% was the actual job, and Thursday "
    "being too embarrassed to admit Wednesday happened — it's finished "
    "now, just late."
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
