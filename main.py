"""Write the cat's one-line review from candidates.md to /output/entry.txt."""

from pathlib import Path


FINAL_MARKER = "## FINAL LINE\n"
SOURCE_PATH = Path(__file__).with_name("candidates.md")
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(line: str) -> str:
    assert line and "\n" not in line and "\r" not in line
    assert len(line) <= 199, f"Entry is too long: {len(line)} characters"
    return line


def main() -> None:
    source = SOURCE_PATH.read_text(encoding="utf-8")
    assert FINAL_MARKER in source, "Final line marker is missing"
    final_line = source.split(FINAL_MARKER, 1)[1].splitlines()[0]

    final_line = validate_entry(final_line)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(final_line.encode("utf-8") + b"\n")


if __name__ == "__main__":
    main()
