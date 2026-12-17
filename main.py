import os
import re
from pathlib import Path

ENTRY_LINE = "Migration Ate Customers (CASCADE was on sale)"


def validate_entry(line: str) -> None:
    """Validate that the alert is a single-line, <=140 char, 3-word + parenthetical string without URLs."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single non-empty line.")
    if len(line) > 140:
        raise ValueError(f"Entry exceeds 140 characters ({len(line)}).")
    if "http://" in line.lower() or "https://" in line.lower():
        raise ValueError("Entry must not contain URLs.")
    match = re.fullmatch(r"(\S+\s+\S+\s+\S+)\s+\([^()]+\)", line)
    if not match:
        raise ValueError("Entry must have exactly three words followed by a parenthetical reason.")


def main() -> None:
    validate_entry(ENTRY_LINE)
    print(ENTRY_LINE)

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(output_dir_env) if output_dir_env else Path("/output")

    try:
        if output_dir.is_dir():
            (output_dir / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
