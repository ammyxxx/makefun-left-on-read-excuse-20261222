import os
from pathlib import Path

ENTRY = 'I left you on read because your "quick question" made me open 14 browser tabs, verify three obscure facts, and win an imaginary argument in the shower. Anyway, yes.'


def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
