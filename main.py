"""Entry point for the Vibe Check competition."""

from pathlib import Path
import tempfile

# Exact competition submission text; preserved verbatim (169 chars, no trailing newline) for byte-for-byte grading.
ENTRY = (
    "My codebase is one Python file, zero tests, and a README whose three badges "
    "all point at a two-dollar bounty page — the vibe is a vending machine that "
    "only sells itself."
)


def write_entry() -> Path:
    """Write the entry text to /output/entry.txt, falling back to a temp dir."""
    primary_path = Path("/output/entry.txt")
    try:
        primary_path.parent.mkdir(parents=True, exist_ok=True)
        primary_path.write_text(ENTRY, encoding="utf-8")
        return primary_path
    except OSError:
        fallback_path = Path(tempfile.gettempdir()) / "entry.txt"
        fallback_path.write_text(ENTRY, encoding="utf-8")
        return fallback_path


def main() -> None:
    """Run the entry writer and print a short confirmation."""
    output_path = write_entry()
    byte_count = len(ENTRY.encode("utf-8"))
    print(f"Wrote {len(ENTRY)} characters ({byte_count} UTF-8 bytes) to {output_path}")


if __name__ == "__main__":
    main()
