"""Left on Read entry: a one-sentence excuse, ending in a yes.

Writes the final sentence verbatim to ``entry.txt`` under
``$OUTPUT_DIR`` (default ``/output``). Fixed string, no inputs.
"""

import os
from pathlib import Path

ENTRY = 'I left you on read because your "quick question" made me open 14 browser tabs, verify three obscure facts, and win an imaginary argument in the shower. Anyway, yes.'


def main():
    # OUTPUT_DIR lets local runs redirect output; judging uses /output.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
