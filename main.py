import os
from pathlib import Path

ENTRY = "Honey, I saved you as 'Do Not Answer' so I'd remember to call you back first. Love, Grandma x"

def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
