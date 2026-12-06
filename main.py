#!/usr/bin/env python3
"""Write the 6 December 2026 world news front-page image to the output directory."""

import os
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def main() -> None:
    repo_root = Path(__file__).resolve().parent
    source_path = repo_root / "entry.png"
    data = source_path.read_bytes()

    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{source_path} is not a valid PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{source_path} exceeds 1 MiB limit ({len(data)} bytes)")

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    target_path = output_dir / "entry.png"
    target_path.write_bytes(data)


if __name__ == "__main__":
    main()
