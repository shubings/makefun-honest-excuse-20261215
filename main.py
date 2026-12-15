import os
from pathlib import Path

ENTRY = "I missed it because I spent Tuesday polishing the easy 90%, Wednesday discovering the last 10% was the actual job, and Thursday being too embarrassed to admit Wednesday happened — it's finished now, just late."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if Path("/output").is_dir() else ".")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    (Path(out_dir) / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
