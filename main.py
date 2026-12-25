"""Deterministic submission entrypoint that copies line.txt to entry.txt."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Prefer MAKEFUN_OUTPUT_DIR when provided; otherwise default to /output.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt next to this script and copy it verbatim to entry.txt."""
    # Anchor to __file__ so invocation from any working directory finds line.txt.
    line_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(line_path.read_bytes())

    # Ensure the output artifact is world-readable regardless of process umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
