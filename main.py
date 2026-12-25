import os
from pathlib import Path

ENTRY = (
    "2/5 for my 2026: thin plot, though the fitness arc peaks in August "
    "when my watch awards me 14 minutes of cardio for staring at a $412 "
    "electric bill."
)


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > 200:
        raise ValueError(f"Entry must be 1..200 chars, got {len(text)}")

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
