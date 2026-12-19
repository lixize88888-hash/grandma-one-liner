import os
from pathlib import Path

# One original grandma line, written to /output/entry.txt.
LINE = "Honey, I saved you as 'Do Not Answer' so I'd remember to call you back first. Love, Grandma x"


def write_entry() -> Path:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    return target


def main() -> None:
    print(f"Wrote {write_entry()}")


if __name__ == "__main__":
    main()
