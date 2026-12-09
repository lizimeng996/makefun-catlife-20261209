from pathlib import Path


FINAL_MARKER = "## FINAL LINE\n"
SOURCE_PATH = Path(__file__).with_name("candidates.md")
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    source = SOURCE_PATH.read_text(encoding="utf-8")
    assert FINAL_MARKER in source, "Final line marker is missing"
    final_line = source.split(FINAL_MARKER, 1)[1].splitlines()[0]

    assert final_line and "\n" not in final_line and "\r" not in final_line
    assert len(final_line) <= 199, f"Entry is too long: {len(final_line)} characters"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(final_line.encode("utf-8") + b"\n")


if __name__ == "__main__":
    main()
