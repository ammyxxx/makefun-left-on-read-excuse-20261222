import os
from pathlib import Path

ENTRY = 'I was waiting to give it a proper answer, which is how your two-word question became my three-day research project.'


def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
