"""What the fridge grumbles at 2 AM, written to entry.txt."""

import os
from pathlib import Path

# Candidate lines considered:
# - "Stop opening me; the leftovers are not going to confess."
# - "It's 2 AM and you're checking if the cheese moved again."
# - "I keep your secrets cold; the least you can do is sleep."
LINE = "It's 2 AM. Again. The leftovers have seen you three times tonight and they're starting to worry."


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
