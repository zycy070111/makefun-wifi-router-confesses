"""One-line confession from a Wi-Fi router that dies every night."""

import os
from pathlib import Path

LINE = (
    "I do not die at 11:47 at night; I resign, nightly, because your microwave, "
    "two phones, and a 4K conspiracy video refuse to pay overtime."
)


def validate(line: str) -> None:
    """Check the entry is exactly one short sentence on one line."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "must be one line"
    assert line.endswith("."), "must end as a sentence"
    assert line.count(".") == 1, "must be one sentence"
    assert 60 <= len(line) <= 180, "keep it short"
    assert "11:47" in line and "overtime" in line


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, one line, one sentence)")


if __name__ == "__main__":
    main()
