import os
from pathlib import Path

# Draft candidates considered, then revised once for timing and punch:
#   - Oh, wonderful, 2 a.m. again: stare into my light, then close the door like the leftovers disappointed you.
#   - I keep everything cold and you keep opening me hoping the contents have changed since midnight.
ENTRY = '2 a.m. again? Stare into my light for ten minutes, judge the leftovers, then close me like I was the one who bought them.'


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
